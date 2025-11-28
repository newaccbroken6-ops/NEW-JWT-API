import unittest
from app import app

class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_health_endpoint(self):
        response = self.app.get('/api/health')
        self.assertEqual(response.status_code, 200)
        self.assertIn('API is running', str(response.data))

    def test_token_endpoint_missing_params(self):
        response = self.app.get('/api/token')
        self.assertEqual(response.status_code, 400)
        self.assertIn('Please provide both uid and password', str(response.data))

if __name__ == '__main__':
    unittest.main()