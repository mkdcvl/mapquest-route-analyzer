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
            "directions": [
                {
                    "instruction": "Turn right",
                    "distance": 0.5
                }
            ]
        }

        self.welcome = self.start_mock("main.display_welcome")
        self.user_input = self.start_mock("main.get_user_input")
        self.get_route = self.start_mock("main.get_route")
        self.display = self.start_mock("main.display_route")
        self.error = self.start_mock("main.display_error")
        self.another = self.start_mock("main.prompt_another_route")

        self.user_input.return_value = (
            "Manila", "Quezon City", "k"
        )

        self.get_route.return_value = self.route
        self.another.return_value = False

    def start_mock(self, target):
        patcher = patch(target)
        mocked = patcher.start()
        self.addCleanup(patcher.stop)
        return mocked

    def test_welcome_banner(self):
        main()

        self.welcome.assert_called_once()

    def test_successful_route_flow(self):
        main()

        self.user_input.assert_called_once()

        self.get_route.assert_called_once_with(
            "Manila", "Quezon City", "k"
        )

        self.display.assert_called_once_with(self.route)
        self.error.assert_not_called()

    def test_metric_unit_flow(self):
        self.user_input.return_value = (
            "Manila", "Quezon City", "k"
        )

        main()

        self.get_route.assert_called_once_with(
            "Manila", "Quezon City", "k"
        )

    def test_english_unit_flow(self):
        self.user_input.return_value = (
            "Manila", "Quezon City", "m"
        )

        self.route["unit"] = "mi"

        main()

        self.get_route.assert_called_once_with(
            "Manila", "Quezon City", "m"
        )

        self.display.assert_called_once_with(self.route)

    def test_runtime_error_handling(self):
        self.get_route.side_effect = RuntimeError(
            "Route retrieval failed"
        )

        main()

        self.error.assert_called_once_with(
            "Route retrieval failed"
        )

        self.display.assert_not_called()

    def test_value_error_handling(self):
        self.get_route.side_effect = ValueError(
            "Invalid location"
        )

        main()

        self.error.assert_called_once_with(
            "Invalid location"
        )

        self.display.assert_not_called()

    def test_analyze_another_route(self):
        self.another.side_effect = [True, False]

        main()

        self.assertEqual(self.user_input.call_count, 2)
        self.assertEqual(self.get_route.call_count, 2)
        self.assertEqual(self.display.call_count, 2)
        self.assertEqual(self.another.call_count, 2)

        self.welcome.assert_called_once()

    def test_exit_application(self):
        self.another.return_value = False

        main()

        self.user_input.assert_called_once()
        self.another.assert_called_once()

    def test_retry_after_failed_route(self):
        self.get_route.side_effect = [
            RuntimeError("Route retrieval failed"),
            self.route
        ]

        self.another.side_effect = [True, False]

        main()

        self.error.assert_called_once_with(
            "Route retrieval failed"
        )

        self.display.assert_called_once_with(self.route)

        self.assertEqual(self.get_route.call_count, 2)


if __name__ == "__main__":
    unittest.main()