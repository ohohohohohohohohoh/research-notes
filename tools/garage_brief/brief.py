"""Build the local edition from public feeds. Python 3.10+; standard library only."""
import hashlib
import html
import json
import os
import re
import sqlite3
import time
import unicodedata
import xml.etree.ElementTree as ET
from bisect import bisect_left
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from http.client import HTTPException
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parent
DAY = 86400
WEEK = 7 * DAY
CN = timezone(timedelta(hours=8))
SIZE_LIMIT = 5_000_000


def load_json(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"))


def stamp(d):
    if not d:
        return 0
    for parse in (datetime.fromisoformat, parsedate_to_datetime):
        try:
            t = parse(d.strip().replace("Z", "+00:00") if parse == datetime.fromisoformat else d)
            if t.tzinfo is not None:
                return int(t.timestamp())
        except (ValueError, TypeError, OverflowError):
            pass
    return 0


class FeedText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def excerpt(raw):
    parser = FeedText()
    parser.feed(raw or "")
    value = " ".join(" ".join(parser.parts).split())
    limit = 85 if re.search(r"[\u3400-\u9fff]", value) else 200
    return value if len(value) <= limit else value[:limit].rstrip() + "…"


def clean_url(url):
    u = urlsplit(url.strip())
    if u.scheme.lower() not in ("https", "http") or not u.hostname or u.username or u.password:
        return ""
    query = [(k, v) for k, v in parse_qsl(u.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in ("fbclid", "gclid")]
    return urlunsplit((u.scheme.lower(), u.netloc.lower(), u.path, urlencode(query), ""))


def local_name(tag):
    return tag.split("}")[-1]


def parse_feed(source, body):
    if source.get("format") == "usgs":
        result = []
        doc = json.loads(body)
        if doc.get("type") != "FeatureCollection":
            raise ValueError("不是 USGS 事件目录")
        for f in doc["features"]:
            p = f["properties"]
            url = clean_url(p["url"])
            if not url:
                continue
            result.append(dict(ref=f["id"], title=p["title"], url=url, published=p["time"] // 1000,
                               summary=f"USGS 目录震级 {p['mag']}，审核状态 {p['status']}。"))
        return result
    root = ET.fromstring(body)
    if local_name(root.tag) not in ("RDF", "rss", "feed"):
        raise ValueError("返回内容不是 RSS 或 Atom")
    result = []
    entries = [node for node in root.iter() if local_name(node.tag) in ("item", "entry")]
    for entry in entries:
        props = {}
        link = ""
        for child in entry:
            key = local_name(child.tag)
            value = "".join(child.itertext()).strip()
            props.setdefault(key, value)
            if key == "link" and child.get("rel", "alternate") == "alternate":
                link = child.get("href") or value or link
        url = clean_url(link)
        title = " ".join(html.unescape(props.get("title", "")).split())
        if not url or not title:
            continue
        published = next((t for key in ("pubDate", "published", "date", "updated")
                          if (t := stamp(props.get(key)))), 0)
        result.append(dict(ref=props.get("guid") or props.get("id") or url, title=title,
                           url=url, published=published, summary=excerpt(props.get("description")
                           or props.get("summary") or "")))
    if entries and not result:
        raise ValueError("条目缺少可读标题或原文链接")
    return result


def fetch(source):
    try:
        req = Request(source["url"], headers={"User-Agent": "GarageBrief/1.0 (personal feed reader)"})
        with urlopen(req, timeout=12) as response:
            body = response.read(SIZE_LIMIT + 1)
        if len(body) > SIZE_LIMIT:
            raise ValueError("订阅内容过大")
        return parse_feed(source, body), ""
    except (OSError, HTTPException, ValueError, KeyError, TypeError, ET.ParseError) as error:
        return [], str(error)[:240]


def setup(db):
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE IF NOT EXISTS items(
            id INTEGER PRIMARY KEY, src TEXT, ref TEXT, url TEXT, published INTEGER,
            first_seen INTEGER, changed INTEGER, version INTEGER, title TEXT, summary TEXT,
            UNIQUE(src, ref));
        CREATE INDEX IF NOT EXISTS recent_items ON items(published);
        CREATE TABLE IF NOT EXISTS revisions(
            item INTEGER, version INTEGER, seen INTEGER, title TEXT, summary TEXT,
            PRIMARY KEY(item, version));
        CREATE TABLE IF NOT EXISTS health(
            src TEXT PRIMARY KEY, success INTEGER, latest INTEGER, count INTEGER, error TEXT);
    """)


def save(db, source, rows, error, now):
    sid = source["id"]
    delta = {}
    if error:
        db.execute("""INSERT INTO health VALUES(?,0,0,0,?)
                      ON CONFLICT(src) DO UPDATE SET error=excluded.error""", (sid, error))
        return delta
    baseline = db.execute("SELECT success FROM health WHERE src=?", (sid,)).fetchone()
    db.execute("INSERT OR REPLACE INTO health VALUES(?,?,?,?,?)",
               (sid, now, max((x["published"] for x in rows), default=0), len(rows), ""))
    for r in rows:
        old = db.execute("SELECT * FROM items WHERE src=? AND ref=?", (sid, r["ref"])).fetchone()
        fields = (r["title"], r["summary"])
        if old is None:
            cur = db.execute("INSERT INTO items VALUES(NULL,?,?,?,?,?,?,1,?,?)",
                             (sid, r["ref"], r["url"], r["published"], now, now, *fields))
            ident, version = cur.lastrowid, 1
        else:
            ident = old["id"]
            db.execute("UPDATE items SET url=?,published=? WHERE id=?",
                       (r["url"], r["published"] or old["published"], ident))
            if (old["title"], old["summary"]) == fields:
                continue
            version = old["version"] + 1
            db.execute("UPDATE items SET changed=?,version=?,title=?,summary=? WHERE id=?",
                       (now, version, *fields, ident))
        db.execute("INSERT INTO revisions VALUES(?,?,?,?,?)", (ident, version, now, *fields))
        if baseline and baseline["success"]:
            delta[ident] = "首次收录" if version == 1 else "源记录修订"
    return delta


def day_key(timestamp):
    return datetime.fromtimestamp(timestamp, CN).strftime("%Y-%m-%d")


def norm(s):
    return " ".join(unicodedata.normalize("NFKC", s).casefold().split())


def grouped(rows, catalogue_sources=()):
    """Join identical URLs or long identical headlines within 36h of the anchor."""
    groups, by_url, by_title = [], {}, defaultdict(list)
    for r in sorted(rows, key=lambda x: (x["published"], x["id"])):
        if r["src"] in catalogue_sources:
            groups.append([r])
            continue
        title = norm(r["title"])
        g = by_url.get(r["url"])
        if g is None and len(title) >= 18:
            g = next((g for ts, g in reversed(by_title[title])
                      if 0 <= r["published"] - ts <= 36 * 3600), None)
        if g is None:
            g = []
            groups.append(g)
        if len(title) >= 18 and not any(group is g for _, group in by_title[title]):
            by_title[title].append((r["published"], g))
        by_url[r["url"]] = g
        g.append(r)
    return groups


def question_match(rows, question):
    for r in rows:
        text = norm(r["title"] + " " + r["summary"])
        if all(any(norm(term) in text for term in terms) for terms in question["terms"]):
            return True
    return False


def comparisons(cards, topics):
    by_topic = defaultdict(lambda: defaultdict(list))
    matches = {}
    def pattern(aliases):
        # English/Portuguese aliases start at a word boundary; some include inflected endings.
        return re.compile("|".join((r"(?<![a-zà-ÿ])" if a[0].isascii() else "") + re.escape(a)
                                  for a in aliases))
    dictionaries = [[(key, pattern(aliases)) for key, aliases in topics[part].items()]
                    for part in ("subjects", "actions")]
    for c in sorted(cards, key=lambda c: c["lead"]["published"]):
        keys = set()
        for r in c["rows"]:
            title = norm(r["title"])
            subjects, actions = [[key for key, rx in side if rx.search(title)] for side in dictionaries]
            keys.update((s, a) for s in subjects for a in actions)
        matches[c["id"]] = keys
        for k in keys:
            by_topic[k][c["lead"]["src"]].append((c["lead"]["published"], c["id"]))
    for c in cards:
        pairs = {}
        when = c["lead"]["published"]
        for key in sorted(matches[c["id"]]):
            for source, index in by_topic[key].items():
                if source == c["lead"]["src"]:
                    continue
                pos = bisect_left(index, when, key=lambda row: row[0])
                near = index[max(pos - 1, 0):pos + 1]
                other_time, other_id = min(near, key=lambda row: abs(row[0] - when))
                distance = abs(other_time - when)
                if distance <= 36 * 3600:
                    pairs.setdefault(other_id, (distance, " · ".join(key)))
        closest = sorted(pairs, key=lambda i: (pairs[i][0], i))[:5]
        c["related"] = [(i, pairs[i][1]) for i in closest]


def make_edition(db, sources, questions, now, topics=None, delta=None):
    by_source = {s["id"]: s for s in sources}
    rows = [dict(r) for r in db.execute(
        """SELECT * FROM items WHERE published BETWEEN ? AND ?
           OR (version>1 AND changed BETWEEN ? AND ? AND published BETWEEN 1 AND ?)""",
        (now - WEEK, now, now - WEEK, now, now)) if r["src"] in by_source]
    histories = defaultdict(list)
    for r in rows:
        if r["version"] > 1:
            histories[r["id"]] = [dict(v) for v in db.execute(
                "SELECT version,seen,title,summary FROM revisions WHERE item=? ORDER BY version DESC LIMIT 4",
                (r["id"],))]
    cards = []
    catalogues = {s["id"] for s in sources if s.get("format") == "usgs"}
    for group in grouped(rows, catalogues):
        # Anchor on the first local observation. Reprints cannot refresh or promote it.
        anchor = min(group, key=lambda r: (r["first_seen"], r["published"], r["id"]))
        src = by_source[anchor["src"]]
        revised = [r for r in group if r["version"] > 1]
        order = max([anchor["published"]] + [r["changed"] for r in revised])
        cards.append(dict(id=anchor["id"], order=order, lane=src["lane"], lead=anchor,
                          revised=bool(revised), matches=[i for i, q in enumerate(questions)
                          if question_match(group, q)], rows=group))
    cards.sort(key=lambda c: (-c["order"], c["id"]))
    comparisons(cards, topics if topics is not None else load_json("topics.json"))
    chosen = {}
    def choose(items, reason, stop):
        for c in items:
            if len(chosen) >= stop:
                break
            chosen.setdefault(c["id"], reason)
    choose((c for c in cards if c["matches"]), "追踪问题有相关材料", 1)
    choose((c for c in cards if c["revised"] and c["id"] not in chosen),
           "来源修改了记录", min(2, len(chosen) + 1))
    compared = [c for c in cards if c["related"] and c["id"] not in chosen]
    compared.sort(key=lambda c: (by_source[c["lead"]["src"]]["language"] != "中文", -c["order"]))
    choose(compared, "同题报道可对照", len(chosen) + 1)
    # Prefer evidence of a decision, release or measurement when filling a section.
    concrete = re.compile(r"\b(decisions?|agreement|announces?|survey results|rejects?|deploys?|launch|results|"
                          r"aprova|publica|anuncia|decisão|mudanças)\b|公布|发布|發布|通过|通過|更新|批准", re.I)
    def section_order(c):
        title = c["lead"]["title"]
        return (int((now - c["order"]) // (3 * DAY)), not bool(concrete.search(title)), -c["order"])
    ranked = sorted(cards, key=section_order)
    lanes = {c["lane"] for c in cards if c["id"] in chosen}
    covered = {other for c in cards if c["id"] in chosen for other, _ in c["related"]}
    for c in ranked:
        if len(chosen) == 7:
            break
        if c["lane"] not in lanes and c["id"] not in covered:
            chosen[c["id"]] = "补入栏目 · " + c["lane"]
            lanes.add(c["lane"])
            covered.update(other for other, _ in c["related"])
    choose(cards, "按时间补入", 7)
    rest = [c for c in cards if c["id"] not in chosen]
    if rest:
        def draw_key(c):
            stable = c["lead"]["src"] + "|" + c["lead"]["ref"]
            return hashlib.sha256((day_key(now) + "|" + stable).encode()).digest()
        chosen[min(rest, key=draw_key)["id"]] = "落选池抽查"
    health = {r["src"]: dict(r) for r in db.execute("SELECT * FROM health")}
    for s in sources:
        h = health[s["id"]]
        h["recent"] = sum(r["src"] == s["id"] for r in rows)
        if h["error"]:
            h["status"] = "抓取失败"
        elif not h["count"]:
            h["status"] = "空订阅"
        elif not h["latest"]:
            h["status"] = "日期缺失"
        elif h["latest"] > now + 300:
            h["status"] = "时间异常"
        elif h["latest"] < now - WEEK:
            h["status"] = "七天无稿"
        else:
            h["status"] = "已接收"
    changes = [(c["id"], "、".join(sorted({delta[r["id"]] for r in c["rows"] if r["id"] in delta})))
               for c in cards if delta and any(r["id"] in delta for r in c["rows"])]
    return dict(now=now, sources=sources, health=health, questions=questions, cards=cards, changes=changes,
                chosen=list(chosen.items()), histories=histories, rows=len(rows))


def render(edition, destination):
    # Embedded JSON is text; escaped delimiters prevent feed content from closing the script.
    data = json.dumps(edition, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    template = (BASE / "reader.html").read_text(encoding="utf-8")
    tmp = destination.with_suffix(".tmp")
    tmp.write_text(template.replace("<!--DATA-->", data), encoding="utf-8")
    os.replace(tmp, destination)


def refresh():
    sources, questions = load_json("sources.json"), load_json("questions.json")
    dest = BASE / "dist"
    dest.mkdir(exist_ok=True)
    db = sqlite3.connect(BASE / "brief.sqlite3", timeout=60)
    try:
        setup(db)
        # Serialize local refreshes so a slower request cannot overwrite a newer edition.
        with db:
            db.execute("BEGIN IMMEDIATE")
            with ThreadPoolExecutor(max_workers=10) as pool:
                results = list(pool.map(fetch, sources))
            now = int(time.time())
            delta = {}
            for s, (rows, error) in zip(sources, results):
                delta.update(save(db, s, rows, error, now))
            edition = make_edition(db, sources, questions, now, delta=delta)
            render(edition, dest / "index.html")
    finally:
        db.close()
    statuses = Counter(h["status"] for h in edition["health"].values())
    print(f"{edition['rows']} records / {len(edition['cards'])} groups / {len(edition['chosen'])} selected")
    print(dict(statuses))
    print(dest / "index.html")


if __name__ == "__main__":
    refresh()
