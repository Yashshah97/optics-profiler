import unittest
from optics_profiler import tests_profiler_test

class TestTestsProfilerTest(unittest.TestCase):
    def test_module_imports(self):
        self.assertIsNotNone(tests_profiler_test)

class TestOpticsMicroProfiler(TestTestsProfilerTest):
    def test_empty(self):
        profiler = tests_profiler_test.OpticsMicroProfiler()
        with unittest.mock.patch('sys.stdout', new_callable=io.StringIO) as s:
            profiler.print(s)
            self.assertEqual(s.getvalue(), '')

    def test_single_step(self):
        profiler = tests_profiler_test.OpticsMicroProfiler()
        profiler.step('step1')
        with unittest.mock.patch('sys.stdout', new_callable=io.StringIO) as s:
            profiler.print(s)
            self.assertIn('step1', s.getvalue())

class TestOpticsMicroProfilerPrint(TestTestsProfilerTest):
    def test_single_step(self):
        profiler = tests_profiler_test.OpticsMicroProfiler()
        profiler.step('step1')
        with unittest.mock.patch('sys.stdout', new_callable=io.StringIO) as f:
            profiler.print(f)
            self.assertIn('step1', f.getvalue())

if __name__ == '__main__':
    unittest.main()
