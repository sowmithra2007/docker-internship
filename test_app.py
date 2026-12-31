import unittest
from unittest.mock import patch, MagicMock
from app import app


class FlaskAppTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hello! My Docker App is Running.", response.data)

    @patch("app.get_db_connection")
    def test_health_success(self, mock_db):
        mock_db.return_value = MagicMock()
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, b"ok")

    @patch("app.get_db_connection")
    def test_health_failure(self, mock_db):
        mock_db.side_effect = Exception("Database unavailable")
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 500)


if __name__ == "__main__":
    unittest.main()
