"""
Unit tests for the Profiler module.

This module contains unit tests for the OpticsMicroProfiler class in the
optics_profiler/profiler.py module.
"""

import unittest
from io import StringIO
from contextlib import redirect_stdout

class TestOpticsMicroProfiler(unittest.TestCase):
    def test_empty(self):
        profiler = OpticsMicroProfiler()
        with StringIO() as s:
            profiler.print(s)
            self.assertEqual(s.getvalue(), '')

    def test_single_step(self):
        profiler = OpticsMicroProfiler()
        profiler.step('step1')
        with StringIO() as s:
            profiler.print(s)
            self.assertIn('step1', s.getvalue())

    def test_multiple_steps(self):
        profiler = OpticsMicroProfiler()
        profiler.step('step1')
        profiler.step('step2')
        with StringIO() as s:
            profiler.print(s)
            self.assertIn('step1', s.getvalue())
            self.assertIn('step2', s.getvalue())

class TestOpticsMicroProfilerPrint(unittest.TestCase):
    def test_empty(self):
        profiler = OpticsMicroProfiler()
        f = StringIO()
        profiler.print(f)
        self.assertEqual(f.getvalue(), '')

    def test_single_step(self):
        profiler = OpticsMicroProfiler()
        profiler.step('step1')
        f = StringIO()
        profiler.print(f)
        self.assertIn('step1', f.getvalue())

if __name__ == '__main__':
    unittest.main()
