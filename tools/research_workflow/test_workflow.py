import json
import unittest
from copy import deepcopy
from functools import lru_cache
from unittest.mock import patch

import run
from agenda import ExperimentError


class WorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = json.loads((run.HERE / "questions.json").read_text(encoding="utf-8"))
        # Cache identical exact calculations across the orchestration scenarios.
        cls.oracle = patch.object(run, "wolfram", lru_cache(maxsize=None)(run.wolfram))
        cls.oracle.start()
        cls.addClassCleanup(cls.oracle.stop)
        cls.normal = run.run_study(cls.cards)

    def test_example_and_provenance(self):
        result = self.normal
        self.assertEqual(result["questions"], {
            "line-estimation": "proved", "plane-estimation": "refuted",
            "service-station": "refuted", "road-station": "open"})
        events = result["events"]
        self.assertEqual([e["data"]["covered"] for e in events if e["kind"] == "probe_result"],
                         [True, True, False])
        optimum, = [e["data"] for e in events if e["kind"] == "minimax_solved"]
        self.assertEqual((optimum["radius"], optimum["center"]), ("13/6", ["0", "5/6"]))
        check, = [e for e in events if e["kind"] == "transfer_result"]
        self.assertEqual(check["data"]["each_pair"], [True] * 3)
        self.assertIs(check["data"]["all_together"], False)
        task = events[check["completed_task"] - 1]
        self.assertEqual({events[p - 1]["kind"] for p in task["parents"]},
                         {"target_opened", "witness"})
        self.assertTrue(all(1 <= p < e["id"] for e in events for p in e["parents"]))

    def test_stop_without_witness(self):
        result = run.run_study(self.cards, max_height=2)
        self.assertEqual(result["questions"][run.PLANE], "open")
        self.assertEqual(result["questions"]["service-station"], "open")
        self.assertEqual(result["events"][-1]["kind"], "search_exhausted")
        self.assertFalse(any(e["kind"] == "transfer_result" for e in result["events"]))

    def test_transfer_disabled(self):
        result = run.run_study(self.cards, transfer=False)
        self.assertEqual(result["questions"][run.PLANE], "refuted")
        self.assertEqual(result["questions"]["service-station"], "open")

    def test_budget_and_resume(self):
        partial = run.run_study(self.cards, budget=2)
        self.assertEqual(partial["stop"]["stopped"], "budget")
        self.assertEqual(partial["questions"][run.PLANE], "open")
        resumed = run.run_study([], previous=partial)
        self.assertEqual(resumed["events"], self.normal["events"])
        self.assertEqual(resumed["stop"]["executed"] + partial["stop"]["executed"], 6)

    def test_late_target_gets_a_new_experiment(self):
        card = deepcopy(self.cards[0])
        card.update(id="assembly", title="三处公差能否共享同一个装配基准点？",
                    radius="7/5", unit="mm",
                    roles={"points": "标称孔位", "center": "基准点", "radius": "公差半径"})
        resumed = run.run_study([card], previous=self.normal)
        self.assertEqual(resumed["events"][:len(self.normal["events"])], self.normal["events"])
        self.assertEqual(resumed["stop"]["executed"], 1)
        check = resumed["events"][-1]["data"]
        self.assertEqual((check["question"], check["refuted"]), ("assembly", True))
        self.assertEqual(check["sites"], [["-7/5", "0"], ["7/5", "0"], ["0", "21/10"]])

    def test_execution_error_does_not_refute(self):
        with patch.object(run, "wolfram", side_effect=ExperimentError("unavailable")):
            result = run.run_study(self.cards)
        self.assertEqual(result["events"][-1]["kind"], "execution_error")
        self.assertEqual(result["questions"][run.LINE], "open")
        self.assertNotIn(run.PLANE, result["questions"])


if __name__ == "__main__":
    unittest.main()
