import unittest
import requests
from unittest.mock import patch

from mapquest_api import get_route


class TestMapQuest(unittest.TestCase):

    def setUp(self):
        self.key_patcher = patch(
            "mapquest_api.MAPQUEST_API_KEY",
            "mock-api-key"
        )
        self.key_patcher.start()
        self.addCleanup(self.key_patcher.stop)

        self.mock_response = {
            "info": {
                "statuscode": 0,
                "messages": []
            },
            "route": {
                "distance": 12.5,
                "formattedTime": "00:30:00",
                "legs": [
                    {
                        "maneuvers": [
                            {
                                "narrative": "Turn right",
                                "distance": 0.5
                            }
                        ]
                    }
                ]
            }
        }

    @patch("mapquest_api.requests.get")
    def test_successful_route(self, mock_get):
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = self.mock_response

        route = get_route("Manila", "Quezon City", "k")

        self.assertIsInstance(route, dict)
        self.assertEqual(route["distance"], 12.5)
        self.assertEqual(route["travel_time"], "00:30:00")

    @patch("mapquest_api.requests.get")
    def test_metric_unit(self, mock_get):
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = self.mock_response

        route = get_route("Manila", "Quezon City", "k")

        self.assertEqual(route["unit"], "km")

    @patch("mapquest_api.requests.get")
    def test_english_unit(self, mock_get):
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = self.mock_response

        route = get_route("Manila", "Quezon City", "m")

        self.assertEqual(route["unit"], "mi")

    @patch("mapquest_api.requests.get")
    def test_route_dictionary_structure(self, mock_get):
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = self.mock_response

        route = get_route("Manila", "Quezon City", "k")

        expected_keys = [
            "origin",
            "destination",
            "distance",
            "unit",
            "travel_time",
            "directions"
        ]

        for key in expected_keys:
            self.assertIn(key, route)

    def test_empty_origin(self):
        with self.assertRaises(ValueError):
            get_route("", "Quezon City", "k")

    def test_empty_destination(self):
        with self.assertRaises(ValueError):
            get_route("Manila", "", "k")

    def test_invalid_unit(self):
        with self.assertRaises(ValueError):
            get_route("Manila", "Quezon City", "x")

    @patch("mapquest_api.MAPQUEST_API_KEY", None)
    def test_missing_api_key(self):
        with self.assertRaisesRegex(RuntimeError, "API key is missing"):
            get_route("Manila", "Quezon City", "k")

    @patch("mapquest_api.requests.get")
    def test_api_timeout(self, mock_get):
        mock_get.side_effect = requests.exceptions.Timeout()

        with self.assertRaisesRegex(RuntimeError, "timed out"):
            get_route("Manila", "Quezon City", "k")

    @patch("mapquest_api.requests.get")
    def test_connection_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.ConnectionError()

        with self.assertRaisesRegex(RuntimeError, "Unable to connect"):
            get_route("Manila", "Quezon City", "k")

    @patch("mapquest_api.requests.get")
    def test_http_error(self, mock_get):
        mock_get.return_value.raise_for_status.side_effect = (
            requests.exceptions.HTTPError("401 Unauthorized")
        )

        with self.assertRaisesRegex(RuntimeError, "HTTP error"):
            get_route("Manila", "Quezon City", "k")

    @patch("mapquest_api.requests.get")
    def test_api_status_error(self, mock_get):
        mock_get.return_value.json.return_value = {
            "info": {
                "statuscode": 402,
                "messages": ["Invalid location"]
            }
        }

        with self.assertRaisesRegex(RuntimeError, "Invalid location"):
            get_route("Manila", "Invalid Location", "k")

    @patch("mapquest_api.requests.get")
    def test_missing_route_information(self, mock_get):
        mock_get.return_value.json.return_value = {
            "info": {
                "statuscode": 0,
                "messages": []
            }
        }

        with self.assertRaisesRegex(RuntimeError, "No route information"):
            get_route("Manila", "Quezon City", "k")

    @patch("mapquest_api.requests.get")
    def test_travel_time_fallback(self, mock_get):
        mock_get.return_value.json.return_value = {
            "info": {"statuscode": 0},
            "route": {
                "distance": 12.5,
                "time": 3661,
                "legs": []
            }
        }

        route = get_route("Manila", "Quezon City", "k")

        self.assertEqual(route["travel_time"], "01:01:01")

    @patch("mapquest_api.requests.get")
    def test_invalid_json_response(self, mock_get):
        mock_get.return_value.json.side_effect = (
            requests.exceptions.JSONDecodeError(
                "Invalid JSON", "", 0
            )
        )

        with self.assertRaisesRegex(RuntimeError, "invalid JSON response"):
            get_route("Manila", "Quezon City", "k")
            
if __name__ == "__main__":
    unittest.main()