import unittest
from unittest.mock import patch

from mapquest_api import get_route


class TestMapQuest(unittest.TestCase):

    def setUp(self):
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


if __name__ == "__main__":
    unittest.main()