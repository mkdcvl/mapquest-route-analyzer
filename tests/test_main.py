import unittest
from unittest.mock import patch

from main import main


class TestMain(unittest.TestCase):

    def setUp(self):
        self.route = {
            "origin": "Manila",
            "destination": "Quezon City",
            "distance": 12.5,
            "unit": "km",
            "travel_time": "00:30:00",
            "directions": []
        }

    @patch("main.display_notification_status")
    @patch("main.send_trip_summary")
    @patch("main.display_route")
    @patch("main.get_route")
    @patch("main.get_user_input")
    @patch("builtins.input", return_value="n")
    def test_successful_application_flow(
        self, mock_input, mock_user_input,
        mock_get_route, mock_display,
        mock_webex, mock_status
    ):
        mock_user_input.return_value = (
            "Manila", "Quezon City", "k"
        )
        mock_get_route.return_value = self.route
        mock_webex.return_value = True

        main()

        mock_get_route.assert_called_once_with(
            "Manila", "Quezon City", "k"
        )
        mock_display.assert_called_once_with(self.route)
        mock_webex.assert_called_once_with(self.route)
        mock_status.assert_called_once_with(True)

    @patch("main.display_error")
    @patch("main.send_trip_summary")
    @patch("main.get_route")
    @patch("main.get_user_input")
    @patch("builtins.input", return_value="n")
    def test_failed_route_no_notification(
        self, mock_input, mock_user_input,
        mock_get_route, mock_webex, mock_error
    ):
        mock_user_input.return_value = (
            "Manila", "Quezon City", "k"
        )
        mock_get_route.side_effect = RuntimeError(
            "Route retrieval failed"
        )

        main()

        mock_webex.assert_not_called()
        mock_error.assert_called_once()

    @patch("main.display_notification_status")
    @patch("main.send_trip_summary")
    @patch("main.display_route")
    @patch("main.get_route")
    @patch("main.get_user_input")
    @patch("builtins.input", return_value="n")
    def test_failed_webex_notification(
        self, mock_input, mock_user_input,
        mock_get_route, mock_display,
        mock_webex, mock_status
    ):
        mock_user_input.return_value = (
            "Manila", "Quezon City", "k"
        )
        mock_get_route.return_value = self.route
        mock_webex.return_value = False

        main()

        mock_display.assert_called_once_with(self.route)
        mock_webex.assert_called_once_with(self.route)
        mock_status.assert_called_once_with(False)


if __name__ == "__main__":
    unittest.main()