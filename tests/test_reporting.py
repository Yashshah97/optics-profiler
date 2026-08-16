import unittest
from optics_profiler import reporting

class TestReporting(unittest.TestCase):
    def test_format_time(self):
        self.assertEqual(reporting.format_time(1e-12), "1.00 ps")
        self.assertEqual(reporting.format_time(1e-9), "1000.00 ns")
        self.assertEqual(reporting.format_time(1e-6), "1000000.00 us")
        self.assertEqual(reporting.format_time(1), "1000.00 ms")

    def test_format_percent(self):
        self.assertEqual(reporting.format_percent(10.5), "11%")

    def test_Report_init(self):
        report = reporting.Report("test", [1, 2, 3], [4, 5, 6])
        self.assertEqual(report.name, "test")
        self.assertEqual(report.times, [1, 2, 3])
        self.assertEqual(report.counts, [4, 5, 6])

    def test_Report_summary(self):
        report = reporting.Report("test", [1, 2, 3], [4, 5, 6])
        summary = report.summary()
        self.assertIn("Total time: ", summary)
        self.assertIn("Average time: ", summary)

    def test_Report_detail(self):
        report = reporting.Report("test", [1, 2, 3], [4, 5, 6])
        detail = report.detail()
        self.assertEqual(len(detail.split("\n")), 6)

    def test_flame_report(self):
        report = reporting.flame_report("test", [1, 2, 3], [4, 5, 6])
        self.assertIn("test\nTotal time: ", report)
        self.assertIn("test\nAverage time: ", report)

if __name__ == "__main__":
    unittest.main()
