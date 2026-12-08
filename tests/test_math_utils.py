import unittest

from src.toolkit.math_utils import average, clamp


class TestClamp(unittest.TestCase):
    def test_returns_value_inside_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_limits_value_to_bounds(self):
        self.assertEqual(clamp(-3, 0, 10), 0)
        self.assertEqual(clamp(42, 0, 10), 10)

    def test_raises_when_low_greater_than_high(self):
        with self.assertRaises(ValueError):
            clamp(1, 10, 0)


class TestAverage(unittest.TestCase):
    def test_computes_mean(self):
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    def test_does_not_mutate_input(self):
        numbers = [3, 1, 2]
        average(numbers)
        self.assertEqual(numbers, [3, 1, 2])

# tests/test_math_utils.py 의 TestAverage 클래스 끝에 추가
    def test_raises_on_empty_input(self):
        with self.assertRaises(ValueError):
            average([])
