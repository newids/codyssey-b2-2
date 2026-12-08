import unittest

from src.utils.list_utils import chunk, unique


class TestChunk(unittest.TestCase):
    def test_splits_into_fixed_size_groups(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_empty_list_returns_empty(self):
        self.assertEqual(chunk([], 3), [])

    def test_raises_on_non_positive_size(self):
        for size in (0, -1):
            with self.subTest(size=size):
                with self.assertRaises(ValueError):
                    chunk([1, 2], size)

    def test_raises_on_non_positive_size(self):
        with self.assertRaises(ValueError):
            chunk([1, 2], 0)


class TestUnique(unittest.TestCase):
    def test_removes_duplicates_keeping_order(self):
        self.assertEqual(unique([3, 1, 3, 2, 1]), [3, 1, 2])

    def test_does_not_mutate_input(self):
        items = [1, 1, 2]
        unique(items)
        self.assertEqual(items, [1, 1, 2])
