import unittest
from app import validate_environment, health_status

class TestApp(unittest.TestCase):
    def test_valid_environments(self):
        for env in ("dev", "test", "prod"):
            self.assertTrue(validate_environment(env))

    def test_invalid_environment(self):
        self.assertFalse(validate_environment("production"))

    def test_health(self):
        self.assertEqual(health_status()["status"], "healthy")
