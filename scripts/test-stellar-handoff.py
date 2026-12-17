import runpy
import unittest
from pathlib import Path

check = runpy.run_path(str(Path(__file__).with_name("check-stellar-handoff.py")))["compare"]
A = {"code": "ONE", "issuer": "example-issuer", "status": "live", "info_href": "https://example.org"}
B = {"code": "TWO", "issuer": "example-issuer", "status": "test"}


class HandoffTests(unittest.TestCase):
    def test_asset_order_is_not_significant(self):
        result = check({"CURRENCIES": [A, B]}, {"CURRENCIES": [B, A]})
        self.assertFalse(any(result.values()))

    def test_detects_field_removal_and_org_drift(self):
        result = check({"VERSION": "2.0.0", "CURRENCIES": [A, B]},
                       {"VERSION": "2.0.1", "CURRENCIES": [{**A, "info_href": None}]})
        self.assertEqual(result, {"organizationChanged": True, "added": 0, "removed": 1, "modified": 1})

    def test_rejects_duplicate_and_unrecognized_status(self):
        for invalid in ([A, A], [{**A, "status": "paused"}]):
            with self.assertRaises(ValueError):
                check({"CURRENCIES": [A]}, {"CURRENCIES": invalid})


if __name__ == "__main__":
    unittest.main()
