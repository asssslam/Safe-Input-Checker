import unittest

import safe_input_checker


class SafeInputCheckerTests(unittest.TestCase):
    def test_valid_division(self):
        self.assertEqual(safe_input_checker.divide(100, 4), 25)

    def test_zero_denominator(self):
        with self.assertRaises(ZeroDivisionError):
            safe_input_checker.divide(100, 0)


if __name__ == "__main__":
    unittest.main()
