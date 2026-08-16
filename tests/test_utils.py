import unittest
from optics_profiler import utils

class TestUtils(unittest.TestCase):
    def test_format_time_ns(self):
        self.assertEqual(utils.format_time_ns(123), "123.00 ns")
        self.assertEqual(utils.format_time_ns(1e6), "1000000.00 ns")
        self.assertEqual(utils.format_time_ns(1e9), "1000000000.00 ms")

    def test_format_time(self):
        self.assertEqual(utils.format_time(0.001), "1.00 μs")
        self.assertEqual(utils.format_time(1), "1.00 s")
        self.assertEqual(utils.format_time(123.45), "123.45 ms")

    def test_format_memory(self):
        self.assertEqual(utils.format_memory(1024), "1024 B")
        self.assertEqual(utils.format_memory(1e6), "1000.00 MB")
        self.assertEqual(utils.format_memory(1e9), "1000.00 GB")

    def test_format_percent(self):
        self.assertEqual(utils.format_percent(0.12345), "12.35 %")
        self.assertEqual(utils.format_percent(1), "100.00 %")

if __name__ == "__main__":
    unittest.main()
