import unittest
import math
from calculator import ScientificCalculator

class TestScientificCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = ScientificCalculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(0, 5), -5)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(-2, 3), -6)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

    def test_sin(self):
        self.assertAlmostEqual(self.calc.sin(math.pi/2), 1.0)
        self.assertAlmostEqual(self.calc.sin(0), 0.0)

    def test_cos(self):
        self.assertAlmostEqual(self.calc.cos(0), 1.0)
        self.assertAlmostEqual(self.calc.cos(math.pi), -1.0)

    def test_tan(self):
        self.assertAlmostEqual(self.calc.tan(0), 0.0)
        self.assertAlmostEqual(self.calc.tan(math.pi/4), 1.0)

    def test_log(self):
        self.assertEqual(self.calc.log(100), 2)
        with self.assertRaises(ValueError):
            self.calc.log(0)
        with self.assertRaises(ValueError):
            self.calc.log(-1)

    def test_ln(self):
        self.assertAlmostEqual(self.calc.ln(math.e), 1.0)
        with self.assertRaises(ValueError):
            self.calc.ln(0)

    def test_sqrt(self):
        self.assertEqual(self.calc.sqrt(16), 4)
        with self.assertRaises(ValueError):
            self.calc.sqrt(-1)

    def test_power(self):
        self.assertEqual(self.calc.power(2, 3), 8)
        self.assertEqual(self.calc.power(9, 0.5), 3)

    def test_factorial(self):
        self.assertEqual(self.calc.factorial(5), 120)
        self.assertEqual(self.calc.factorial(0), 1)
        with self.assertRaises(ValueError):
            self.calc.factorial(-1)
        with self.assertRaises(ValueError):
            self.calc.factorial(1.5)

if __name__ == '__main__':
    unittest.main()
