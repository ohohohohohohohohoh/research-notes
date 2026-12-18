import json
import sqlite3
import unittest

import brief


NOW = 1_800_000_000


def source(key, **extra):
    return dict(id=key, name=key, language="英语", lane=key, kind="媒体", **extra)


def story(key, title=None, published=NOW):
    return dict(ref=str(key), title=title or f"Distinct public bulletin number {key}",
                published=published, url=f"https://publisher.example/story/{key}", summary="")


class Replay(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        brief.setup(self.db)
        self.sources = [source("papers")]

    def tearDown(self):
        self.db.close()

    def save(self, rows, now=NOW, error="", which=0):
        brief.save(self.db, self.sources[which], rows, error, now)

    def edition(self, now=NOW):
        return brief.make_edition(self.db, self.sources, [], now)

    def test_hundred_copies_leave_front_page_unchanged(self):
        self.sources.append(source("reprints"))
        self.save([story(i, published=NOW-i*60) for i in range(24)])
        self.save([], which=1)
        before = self.edition()
        target = before["cards"][-1]["lead"]
        self.save([story("copy"+str(i), target["title"]) for i in range(100)], NOW+75, which=1)
        after = self.edition(NOW+75)
        self.assertEqual(before["chosen"], after["chosen"])
        self.assertEqual((after["rows"],len(after["cards"]),len(after["chosen"])), (124,24,8))
        self.assertEqual(len(after["cards"][-1]["rows"]),101)
        self.assertEqual(sum(reason=="落选池抽查" for _, reason in after["chosen"]),1)

    def test_revision_reopens_old_record_once_then_replay_is_idempotent(self):
        r = story(4, "Notice opening on June 10", NOW-12*brief.DAY)
        self.save([r])
        self.assertFalse(self.edition()["cards"])
        update = dict(r, title="Notice opening on June 11")
        self.save([update], NOW+1)
        self.save([update], NOW+2)
        edition = self.edition(NOW+2)
        self.assertEqual(edition["chosen"], [(1,"来源修改了记录")])
        self.assertEqual([v["title"] for v in edition["histories"][1]], [update["title"],r["title"]])

    def test_delta_uses_last_successful_baseline(self):
        s=self.sources[0]
        self.assertEqual(brief.save(self.db,s,[story(1)],"",NOW),{})
        self.save([],NOW+1,"timeout")
        rows=[story(1,"Revised official notice"),story(2)]
        delta=brief.save(self.db,s,rows,"",NOW+2)
        self.assertEqual(delta,{1:"源记录修订",2:"首次收录"})
        d=brief.make_edition(self.db,self.sources,[],NOW+2,delta=delta)
        self.assertEqual(dict(d["changes"]),delta)
        self.assertFalse(brief.save(self.db,s,rows,"",NOW+3))

    def test_empty_old_unreachable_and_future_are_distinguishable(self):
        self.save([])
        self.assertEqual(self.edition()["health"]["papers"]["status"], "空订阅")
        self.save([story(1, published=NOW-8*brief.DAY)])
        self.assertEqual(self.edition()["health"]["papers"]["status"], "七天无稿")
        self.save([story(2)])
        self.save([], NOW+1, "HTTP 503")
        d = self.edition(NOW+1)
        self.assertEqual(d["health"]["papers"]["status"], "抓取失败")
        self.assertEqual(d["health"]["papers"]["success"], NOW)
        self.assertEqual(len(d["cards"]),1)
        self.save([story(3, published=NOW+brief.DAY)])
        self.assertEqual(self.edition()["health"]["papers"]["status"], "时间异常")
        self.assertEqual(len(self.edition()["cards"]),1)

    def test_distinct_readings_with_same_headline_and_corrected_magnitude(self):
        s = source("catalogue", format="usgs")
        self.sources = [s]
        def catalogue(magnitude):
            rows = [{"id":k,"properties":{"url":"https://catalogue.example/"+k,"time":NOW*1000,
                    "title":f"M {m} - Same region","mag":m,"status":"reviewed"}}
                    for k,m in [("a",magnitude),("b",5.0)]]
            return brief.parse_feed(s,json.dumps({"type":"FeatureCollection","features":rows}).encode())
        self.save(catalogue(5.0))
        self.assertEqual(len(self.edition()["cards"]),2)
        self.save(catalogue(5.3), NOW+2)
        d = self.edition(NOW+2)
        self.assertEqual((len(d["cards"]),len(d["histories"])),(2,1))
        self.assertIn("5.3",d["histories"][1][0]["summary"])
        self.assertIn("5.0",d["histories"][1][1]["summary"])

    def test_cross_language_and_conflicting_headlines_stay_separate(self):
        self.sources.append(source("wire"))
        self.save([story(1, "西班牙大选投票结束"),story(2,"Spain election poll points to a loss",NOW-3*brief.DAY)])
        self.save([story(3,"Spain election poll points to a win")],which=1)
        cards=self.edition()["cards"]
        self.assertEqual(len(cards),3)
        self.assertEqual([len(c["related"]) for c in cards],[1,1,0])

    def test_subscription_validation_and_canonical_links(self):
        with self.assertRaises(ValueError):
            brief.parse_feed(self.sources[0],b"<html><body>Sign in</body></html>")
        xml=b"""<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>tag:one</id><title>Test</title>
        <link href="https://EXAMPLE.org/a?id=1&amp;utm_medium=rss"/><updated>2026-01-05T03:00:00Z</updated>
        <summary type="html">&lt;p&gt;Public bulletin&lt;/p&gt;</summary></entry></feed>"""
        item=brief.parse_feed(self.sources[0],xml)[0]
        self.assertEqual((item["url"],item["summary"]),("https://example.org/a?id=1","Public bulletin"))
        self.assertGreater(item["published"],0)
        self.assertFalse(brief.clean_url("javascript:alert(1)"))


if __name__ == "__main__":
    unittest.main()
