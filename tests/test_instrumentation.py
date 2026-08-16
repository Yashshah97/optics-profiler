"""Smoke tests for instrumentation."""
import unittest

from optics_profiler import instrumentation


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(instrumentation, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(instrumentation) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
