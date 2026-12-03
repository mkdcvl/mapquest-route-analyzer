import os
import unittest
from unittest.mock import patch, Mock

import requests
from webex_api import format_trip_summary, send_trip_summary


SAMPLE_ROUTE = {
    "origin": "Manila",
    "destination": "Quezon City",
    "distance": 12.50,
    "unit": "km",
    "travel_time": "00:30:00",
    "directions": [
        {
            "instruction": "Turn left",
            "distance": 2.50
        },
        {
            "instruction": "Continue straight",
            "distance": 10.00
        }
    ]
}

MOCK_ENV = {
    "WEBEX_BOT_TOKEN": "fake_token",
    "WEBEX_ROOM_ID": "fake_room_id"
}


class TestFormatTripSummary(unittest.TestCase):

    def test_summary_title(self):
        result = format_trip_summary(SAMPLE_ROUTE)
        self.assertIn("MapQuest Route Analyzer: Trip Summary", result)

    def test_origin_and_destination(self):
        result = format_trip_summary(SAMPLE_ROUTE)
        self.assertIn("Manila", result)
        self.assertIn("Quezon City", result)

    def test_distance_format(self):
        result = format_trip_summary(SAMPLE_ROUTE)
        self.assertIn("12.50 km", result)

    def test_travel_time(self):
        result = format_trip_summary(SAMPLE_ROUTE)
        self.assertIn("00:30:00", result)

    def test_directions(self):
        result = format_trip_summary(SAMPLE_ROUTE)
        self.assertIn("First 2 directions", result)
        self.assertIn("Turn left (2.50 km)", result)
        self.assertIn("Continue straight (10.00 km)", result)

    def test_maximum_five_directions(self):
        route = SAMPLE_ROUTE.copy()
        route["directions"] = [
            {"instruction": f"Step {i}", "distance": 1}
            for i in range(1, 8)
        ]

        result = format_trip_summary(route)

        self.assertIn("First 5 directions", result)
        self.assertIn("Step 5", result)
        self.assertNotIn("Step 6", result)
        self.assertNotIn("Step 7", result)

    def test_no_directions(self):
        route = SAMPLE_ROUTE.copy()
        route["directions"] = []

        result = format_trip_summary(route)

        self.assertNotIn("directions:", result)

    def test_default_values(self):
        result = format_trip_summary({})

        self.assertIn("**From:** N/A", result)
        self.assertIn("**To:** N/A", result)
        self.assertIn("0.00 km", result)
        self.assertIn("**Travel time:** N/A", result)

    def test_miles_unit(self):
        route = SAMPLE_ROUTE.copy()
        route["unit"] = "mi"

        result = format_trip_summary(route)

        self.assertIn("12.50 mi", result)
        self.assertIn("Turn left (2.50 mi)", result)


class TestSendTripSummary(unittest.TestCase):

    @patch.dict(os.environ, MOCK_ENV)
    @patch("webex_api.requests.post")
    def test_successful_notification(self, mock_post):
        mock_post.return_value = Mock(status_code=200)

        result = send_trip_summary(SAMPLE_ROUTE)

        self.assertTrue(result)
        mock_post.assert_called_once()

    @patch.dict(os.environ, MOCK_ENV)
    @patch("webex_api.requests.post")
    def test_invalid_token(self, mock_post):
        mock_post.return_value = Mock(
            status_code=401,
            text="Unauthorized"
        )

        result = send_trip_summary(SAMPLE_ROUTE)

        self.assertFalse(result)

    @patch.dict(os.environ, MOCK_ENV)
    @patch("webex_api.requests.post")
    def test_request_timeout(self, mock_post):
        mock_post.side_effect = requests.exceptions.Timeout

        result = send_trip_summary(SAMPLE_ROUTE)

        self.assertFalse(result)

    @patch.dict(os.environ, MOCK_ENV)
    @patch("webex_api.requests.post")
    def test_connection_error(self, mock_post):
        mock_post.side_effect = requests.exceptions.ConnectionError

        result = send_trip_summary(SAMPLE_ROUTE)

        self.assertFalse(result)

    @patch.dict(os.environ, {
        "WEBEX_BOT_TOKEN": "",
        "WEBEX_ROOM_ID": "fake_room_id"
    })
    @patch("webex_api.requests.post")
    def test_missing_token(self, mock_post):
        result = send_trip_summary(SAMPLE_ROUTE)

        self.assertFalse(result)
        mock_post.assert_not_called()

    @patch.dict(os.environ, {
        "WEBEX_BOT_TOKEN": "fake_token",
        "WEBEX_ROOM_ID": ""
    })
    @patch("webex_api.requests.post")
    def test_missing_room_id(self, mock_post):
        result = send_trip_summary(SAMPLE_ROUTE)

        self.assertFalse(result)
        mock_post.assert_not_called()

    @patch.dict(os.environ, MOCK_ENV)
    @patch("webex_api.requests.post")
    def test_server_error(self, mock_post):
        mock_post.return_value = Mock(
            status_code=500,
            text="Internal Server Error"
        )

        result = send_trip_summary(SAMPLE_ROUTE)

        self.assertFalse(result)

    @patch.dict(os.environ, MOCK_ENV)
    @patch("webex_api.requests.post")
    def test_correct_request_payload(self, mock_post):
        mock_post.return_value = Mock(status_code=200)

        send_trip_summary(SAMPLE_ROUTE)

        mock_post.assert_called_once_with(
            "https://webexapis.com/v1/messages",
            headers={
                "Authorization": "Bearer fake_token",
                "Content-Type": "application/json"
            },
            json={
                "roomId": "fake_room_id",
                "markdown": format_trip_summary(SAMPLE_ROUTE)
            },
            timeout=10
        )


if __name__ == "__main__":
    unittest.main()