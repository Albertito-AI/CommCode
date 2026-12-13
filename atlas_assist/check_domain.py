import unittest
from copy import deepcopy
from domain import EXAMPLE, analyse


class InventoryTests(unittest.TestCase):
    def test_shared_edits_and_active_session(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["shared_path_count"], 1)
        self.assertEqual(result["tasks"][0]["overlaps"], ["repair"])
        self.assertIn("possibly_running", result["tasks"][1]["concerns"])
        self.assertNotIn("src/totals.js", str(result))

    def test_conflicting_digest_and_rollback_label(self):
        data = deepcopy(EXAMPLE)
        data["tasks"][0]["files"][0]["finding"] = "changed_or_unavailable"
        report = analyse(data)
        self.assertIn("inconsistent_candidate", report["tasks"][0]["concerns"])

    def test_unreadable_and_partial(self):
        data = {"truncated": True, "scanned": 200, "tasks": [
            {"id": "x", "state": "unreadable", "canAttemptRollback": False,
             "finding": "record_needs_manual_review"}
        ]}
        report = analyse(data)
        self.assertIn("missing_file_evidence", report["tasks"][0]["concerns"])
        self.assertIn("Complete", report["next"])

    def test_reject_merged_inventories(self):
        with self.assertRaises(ValueError):
            analyse({**EXAMPLE, "scanned": 4, "tasks": EXAMPLE["tasks"] * 2})
