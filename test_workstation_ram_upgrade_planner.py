import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import plan

def row(host, installed, avg, peak, slots):
    return {"hostname": host, "installed_ram_gb": str(installed),
            "avg_used_gb": str(avg), "peak_used_gb": str(peak),
            "free_slots": str(slots)}

class TestWorkstationRamUpgradePlanner(unittest.TestCase):
    def test_high_peak_is_upgrade_now(self):
        r, _ = plan([row("WS-1", 8, 5.0, 7.6, 0)])
        self.assertEqual(r[0]["verdict"], "UPGRADE NOW")

    def test_mid_peak_is_plan_upgrade(self):
        r, _ = plan([row("WS-1", 16, 6.0, 12.0, 2)])
        self.assertEqual(r[0]["verdict"], "PLAN UPGRADE")

    def test_low_peak_is_ok(self):
        r, _ = plan([row("WS-1", 16, 6.0, 8.0, 2)])
        self.assertEqual(r[0]["verdict"], "OK")

    def test_recommended_size_covers_peak_plus_margin(self):
        r, _ = plan([row("WS-1", 8, 5.0, 7.6, 1)])
        self.assertEqual(r[0]["recommended"], 16)

    def test_recommended_size_exceeds_installed(self):
        r, _ = plan([row("WS-1", 32, 20.0, 29.9, 0)])
        self.assertEqual(r[0]["recommended"], 64)

    def test_85_percent_boundary_is_upgrade_now(self):
        r, _ = plan([row("WS-1", 20, 10.0, 17.0, 1)])
        self.assertEqual(r[0]["verdict"], "UPGRADE NOW")

    def test_sorted_highest_peak_first(self):
        r, _ = plan([row("WS-1", 16, 6.0, 8.0, 2),
                     row("WS-2", 8, 5.0, 7.6, 0)])
        self.assertEqual([w["hostname"] for w in r], ["WS-2", "WS-1"])

    def test_invalid_row_is_skipped(self):
        r, skipped = plan([row("WS-1", 8, 5.0, 7.6, 0),
                           {"hostname": "WS-2", "installed_ram_gb": "x",
                            "avg_used_gb": "1", "peak_used_gb": "1",
                            "free_slots": "0"}])
        self.assertEqual((len(r), skipped), (1, 1))

    def test_empty_input(self):
        self.assertEqual(plan([]), ([], 0))

if __name__ == "__main__":
    unittest.main()
