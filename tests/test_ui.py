import unittest
from unittest.mock import patch

from ui import get_user_input, display_route


class TestUI(unittest.TestCase):

    @patch("builtins.input")
    def test_metric_selection(self, mock_input):
        mock_input.side_effect = [
            "Manila",
            "Quezon City",
            "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(origin, "Manila")
        self.assertEqual(destination, "Quezon City")
        self.assertEqual(unit, "k")

    @patch("builtins.input")
    def test_english_selection(self, mock_input):
        mock_input.side_effect = [
            "Manila",
            "Quezon City",
            "2"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(unit, "m")

    @patch("builtins.input")
    def test_empty_origin(self, mock_input):
        mock_input.side_effect = [
            "",
            "Manila",
            "Quezon City",
            "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(origin, "Manila")

    @patch("builtins.input")
    def test_empty_destination(self, mock_input):
        mock_input.side_effect = [
            "Manila",
            "",
            "Quezon City",
            "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(destination, "Quezon City")

    @patch("builtins.input")
    def test_invalid_unit_selection(self, mock_input):
        mock_input.side_effect = [
            "Manila",
            "Quezon City",
            "5",
            "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(unit, "k")

    def test_display_route(self):
        route = {
            "origin": "Manila",
            "destination": "Quezon City",
            "distance": 12.5,
            "unit": "km",
            "travel_time": "00:30:00",
            "directions": [
                {
                    "instruction": "Turn right",
                    "distance": 0.5
                }
            ]
        }

        display_route(route)


if __name__ == "__main__":
    unittest.main()