import unittest


class TestEnvironment(unittest.TestCase):

    def test_requests_installed(self):
        import requests
        self.assertIsNotNone(requests)

    def test_rich_installed(self):
        import rich
        self.assertIsNotNone(rich)

    def test_dotenv_installed(self):
        import dotenv
        self.assertIsNotNone(dotenv)


if __name__ == "__main__":
    unittest.main()