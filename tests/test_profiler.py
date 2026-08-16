import unittest
from optics_profiler import profiler

class TestProfiler(unittest.TestCase):
    def test_profiler(self):
        profiler = profiler.Profiler()
        profiler.mark("test")
        self.assertEqual(profiler.stats["test"], 0)
        profiler.mark("test")
        self.assertGreater(profiler.stats["test"], 0)

    def test_profile_decorator(self):
        @profiler.profile
        def example_function():
            time.sleep(0.1)
        example_function()

if __name__ == "__main__":
    unittest.main()
