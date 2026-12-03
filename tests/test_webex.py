import unittest
import requests
from unittest.mock import patch

from webex_api import send_trip_summary


class TestWebex(unittest.TestCase):

    def setUp(self):
        self.route = {
            "origin": "Manila",
            "destination": "Quezon City",
            "distance": 12.5,
            "unit": "km",
            "travel_time": "00:30:00",
            "directions": []
        }

    @patch("webex_api.requests.post")
    def test_successful_notification(self, mock_post):
        mock_post.return_value.status_code = 200

        result = send_trip_summary(self.route)

        self.assertTrue(result)
        mock_post.assert_called_once()

    @patch("webex_api.requests.post")
    def test_invalid_token(self, mock_post):
        mock_post.return_value.status_code = 401
        mock_post.return_value.raise_for_status.side_effect = (
            requests.exceptions.HTTPError("Unauthorized")
        )

        result = send_trip_summary(self.route)

        self.assertFalse(result)

    @patch("webex_api.requests.post")
    def test_server_error(self, mock_post):
        mock_post.return_value.status_code = 500
        mock_post.return_value.raise_for_status.side_effect = (
            requests.exceptions.HTTPError("Server error")
        )

        result = send_trip_summary(self.route)

        self.assertFalse(result)

    @patch("webex_api.requests.post")
    def test_connection_timeout(self, mock_post):
        mock_post.side_effect = requests.exceptions.Timeout()

        result = send_trip_summary(self.route)

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()