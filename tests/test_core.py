import unittest
from optics_profiler import core

class TestCore(unittest.TestCase):

    def test_profiler_init(self):
        profiler = core.Profiler()
        self.assertEqual(profiler._start_times, {})
        self.assertEqual(profiler._end_times, {})

    def test_profiler_start(self):
        profiler = core.Profiler()
        profiler.start("example")
        self.assertIn("example", profiler._start_times)
        self.assertNotIn("example", profiler._end_times)

    def test_profiler_end(self):
        profiler = core.Profiler()
        profiler.start("example")
        profiler.end("example")
        self.assertNotIn("example", profiler._start_times)
        self.assertIn("example", profiler._end_times)

    def test_profiler_report_empty(self):
        profiler = core.Profiler()
        report = profiler.report()
        self.assertEqual(report, "No timers have been recorded.")

    def test_profiler_report_single_timer(self):
        profiler = core.Profiler()
        profiler.start("example")
        time.sleep(1)
        profiler.end("example")
        report = profiler.report()
        self.assertIn("  1 |", report)

if __name__ == "__main__":
    unittest.main()
