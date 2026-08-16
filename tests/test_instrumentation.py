import unittest
from unittest.mock import patch
from optics_profiler import instrumentation

class TestInstrumentation(unittest.TestCase):

    def test_instrument(self):
        @instrumentation.instrument
        def add(a, b):
            return a + b

        result = add(2, 3)
        self.assertEqual(result, 5)

    @patch('builtins.print')
    def test_instrument_prints_report(self, mock_print):
        @instrumentation.instrument
        def add(a, b):
            time.sleep(0.1) # Simulate some work
            return a + b

        add(2, 3)
        self.assertTrue(mock_print.called)

    def test_add_function(self):
        instrumentation_instance = instrumentation.get_instrumentation()
        instrumented_add = instrumentation_instance.add_function('add')(lambda x, y: x + y)
        result = instrumented_add(2, 3)
        self.assertEqual(result, 5)

if __name__ == '__main__':
    unittest.main()
