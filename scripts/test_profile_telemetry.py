import datetime as dt
import unittest
import xml.etree.ElementTree as ET
from profile_telemetry import render, streaks, validate

class TelemetryTests(unittest.TestCase):
    def setUp(self):
        start = dt.date(2026, 1, 1)
        days = [{"date":str(start+dt.timedelta(days=i)), "contributionCount": 2 if i<10 else 0} for i in range(365)]
        self.data = {"days":days,"total":20,"repos":3,"stars":2,"followers":1}
    def test_render(self):
        stats, arcade = render(self.data)
        ET.fromstring(stats); ET.fromstring(arcade)
        self.assertIn("TEN ACTIVE DAYS",stats)
        self.assertIn("UNLOCKED",stats)
        self.assertIn("10 active days",arcade)
        self.assertEqual(arcade.count(" contributions</title>"),365)
    def test_streaks(self):
        self.assertEqual(streaks([1,1,0,2,2,2,0]),(3,3))
        self.assertEqual(streaks([1,0,0]),(0,1))
    def test_short_calendar(self):
        self.data["days"]=self.data["days"][:10]
        stats,arcade=render(self.data)
        self.assertIn("2026-01-01 / 2026-01-10",stats)
        self.assertIn("10 active days",arcade)
    def test_bad_total(self):
        self.data["total"]=22
        with self.assertRaises(ValueError): validate(self.data)
    def test_missing_day(self):
        self.data["days"].pop(100)
        with self.assertRaises(ValueError): validate(self.data)

if __name__ == "__main__":
    unittest.main()
