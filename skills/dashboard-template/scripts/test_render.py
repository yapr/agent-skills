import copy
from datetime import date, timedelta
import unittest

from render import render


class DashboardTest(unittest.TestCase):
    def setUp(self):
        self.data = {
            "title": "Synthetic weekly report", "metric": "Visits", "unit": "PV",
            "source": "Synthetic daily counts", "end": "2026-12-20",
            "values": {(date(2026, 12, 7) + timedelta(days=i)).isoformat(): (
                1 if i < 7 else 2) for i in range(14)},
        }

    def test_complete_and_deterministic(self):
        output = render(self.data)
        self.assertEqual(output, render(copy.deepcopy(self.data)))
        self.assertIn('+100.0%', output)
        self.assertIn('>14 <small>PV', output)
        self.assertIn('>7 <small>PV', output)

    def test_missing_not_zero(self):
        self.data["values"].pop("2026-12-17")
        self.data["values"]["2026-12-18"] = 0
        output = render(self.data)
        self.assertIn('2026-12-17</th><td>未取得', output)
        self.assertIn('2026-12-18</th><td>0', output)
        self.assertIn('比較不可', output)
        self.assertEqual(output.count('<polyline'), 2)

    def test_zero_baseline(self):
        for k in list(self.data["values"])[:7]:
            self.data["values"][k] = 0
        self.assertIn('比較不可', render(self.data))

    def test_escape_and_reuse(self):
        self.data.update(title="<script>alert(1)</script>", metric="Issues", unit="件",
                         breakdown={"<img onerror=alert(1)>": 3})
        output = render(self.data)
        self.assertNotIn("<script>", output)
        self.assertNotIn("<img", output)
        self.assertIn("Issues（件）", output)

    def test_invalid_counts_and_dates(self):
        for value in (-1, True, 1.5, "1"):
            self.data["values"]["2026-12-07"] = value
            with self.assertRaises(ValueError):
                render(self.data)
        self.data["values"]["2026-12-07"] = 0
        self.data["values"]["2026-12-21"] = 3
        with self.assertRaises(ValueError):
            render(self.data)


if __name__ == "__main__":
    unittest.main()
