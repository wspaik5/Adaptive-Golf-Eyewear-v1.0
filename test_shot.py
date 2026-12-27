import unittest
from shot_demo import distances, example


class TestShot(unittest.TestCase):
    def test_search(self):
        s = example()["searching"]
        self.assertEqual(s["walk_to_area_m"], 25)
        self.assertIsNone(s["remaining_m"])
        self.assertIsNone(s["total_m"])

    def test_off_line(self):
        d = example()["identified"]
        self.assertEqual((d["initial_m"], d["total_m"], d["remaining_m"],
                          d["spoken_remaining_m"]), (320, 181.1, 141.4, 140))
        self.assertNotEqual(d["remaining_m"], d["initial_m"]-d["total_m"])

    def test_prediction_retained(self):
        a = example()
        self.assertEqual(a["searching"]["predicted_xy_m"], a["identified"]["predicted_xy_m"])
        self.assertIsNone(a["identified"]["walk_to_area_m"])

    def test_inside(self):
        self.assertEqual(distances((0,0),(9,0),(5,0),3,(6,0))["walk_to_area_m"], 0)

    def test_past_pin(self):
        self.assertEqual(distances((0,0),(9,0),(11,0),2,(6,0),(12,0))["remaining_m"], 3)

    def test_bad_input(self):
        for radius in (-1, float("nan")):
            with self.assertRaises(ValueError):
                distances((0,0),(9,0),(5,0),radius,(6,0))
