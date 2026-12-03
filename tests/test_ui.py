import unittest
from unittest.mock import patch
from io import StringIO
from rich.console import Console

from ui import (
    get_user_input,
    display_route,
    display_welcome,
    display_error,
    display_warning,
    display_notification_status,
    prompt_another_route
)


class TestUI(unittest.TestCase):

    def setUp(self):
        self.output = StringIO()

        self.test_console = Console(
            file=self.output,
            force_terminal=False,
            color_system=None,
            width=120
        )

        self.console_patcher = patch(
            "ui.console",
            self.test_console
        )

        self.console_patcher.start()
        self.addCleanup(self.console_patcher.stop)

        self.route = {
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

    @patch("ui.console.input")
    def test_metric_selection(self, mock_input):
        mock_input.side_effect = [
            "Manila", "Quezon City", "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(origin, "Manila")
        self.assertEqual(destination, "Quezon City")
        self.assertEqual(unit, "k")

    @patch("ui.console.input")
    def test_english_selection(self, mock_input):
        mock_input.side_effect = [
            "Manila", "Quezon City", "2"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(unit, "m")

    @patch("ui.console.input")
    def test_empty_origin(self, mock_input):
        mock_input.side_effect = [
            "", "Manila", "Quezon City", "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(origin, "Manila")
        self.assertIn(
            "Starting location cannot be empty",
            self.output.getvalue()
        )

    @patch("ui.console.input")
    def test_empty_destination(self, mock_input):
        mock_input.side_effect = [
            "Manila", "", "Quezon City", "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(destination, "Quezon City")
        self.assertIn(
            "Destination cannot be empty",
            self.output.getvalue()
        )

    @patch("ui.console.input")
    def test_invalid_unit_selection(self, mock_input):
        mock_input.side_effect = [
            "Manila", "Quezon City", "5", "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(unit, "k")
        self.assertIn(
            "Invalid selection",
            self.output.getvalue()
        )

    def test_display_route(self):
        display_route(self.route)

        output = self.output.getvalue()

        self.assertIn("TRIP SUMMARY", output)
        self.assertIn("Manila", output)
        self.assertIn("Quezon City", output)
        self.assertIn("12.50 km", output)
        self.assertIn("00:30:00", output)

    def test_display_directions(self):
        display_route(self.route)

        output = self.output.getvalue()

        self.assertIn("TURN-BY-TURN DIRECTIONS", output)
        self.assertIn("Turn right", output)
        self.assertIn("0.50 km", output)

    def test_no_directions(self):
        self.route["directions"] = []

        display_route(self.route)

        output = self.output.getvalue()

        self.assertIn("TRIP SUMMARY", output)
        self.assertNotIn("TURN-BY-TURN DIRECTIONS", output)

    def test_display_english_distance(self):
        self.route["unit"] = "mi"

        display_route(self.route)

        self.assertIn(
            "12.50 mi",
            self.output.getvalue()
        )

    def test_display_welcome(self):
        display_welcome()

        self.assertIn(
            "MAPQUEST ROUTE ANALYZER",
            self.output.getvalue()
        )

    def test_display_error(self):
        display_error("Invalid location")

        output = self.output.getvalue()

        self.assertIn("Error", output)
        self.assertIn("Invalid location", output)

    def test_display_warning(self):
        display_warning("Connection problem")

        output = self.output.getvalue()

        self.assertIn("Warning", output)
        self.assertIn("Connection problem", output)

    def test_successful_notification_status(self):
        display_notification_status(True)

        self.assertIn(
            "Trip summary sent to Webex successfully",
            self.output.getvalue()
        )

    def test_failed_notification_status(self):
        display_notification_status(False)

        self.assertIn(
            "Failed to send trip summary to Webex",
            self.output.getvalue()
        )

    @patch("ui.console.input", return_value="y")
    def test_another_route_yes(self, mock_input):
        self.assertTrue(prompt_another_route())

    @patch("ui.console.input", return_value="n")
    def test_another_route_no(self, mock_input):
        self.assertFalse(prompt_another_route())

    @patch("ui.console.input")
    def test_another_route_invalid_input(self, mock_input):
        mock_input.side_effect = ["x", "n"]

        self.assertFalse(prompt_another_route())
        self.assertIn(
            "Please enter Y or N",
            self.output.getvalue()
        )

    @patch("ui.console.input")
    def test_whitespace_input(self, mock_input):
        mock_input.side_effect = [
            "   ",
            "  Manila  ",
            "  Quezon City  ",
            "1"
        ]

        origin, destination, unit = get_user_input()

        self.assertEqual(origin, "Manila")
        self.assertEqual(destination, "Quezon City")
        self.assertEqual(unit, "k")


if __name__ == "__main__":
    unittest.main()