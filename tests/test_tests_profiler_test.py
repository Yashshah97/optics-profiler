"""Smoke tests for tests_profiler_test."""
import unittest

from optics_profiler import tests_profiler_test


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(tests_profiler_test, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(tests_profiler_test) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
