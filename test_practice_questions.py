import unittest
import practice_questions as pq
from io import StringIO
import sys


class TestPracticeQuestions(unittest.TestCase):

    # 1
    def test_check_even(self):
        self.assertEqual(pq.check_even(4), "Even")
        self.assertEqual(pq.check_even(7), "Odd")

    # 2
    def test_grade_score(self):
        self.assertEqual(pq.grade_score(85), "A")
        self.assertEqual(pq.grade_score(72), "B")
        self.assertEqual(pq.grade_score(65), "C")
        self.assertEqual(pq.grade_score(55), "D")
        self.assertEqual(pq.grade_score(30), "F")

    # 3
    def test_multiply_numbers(self):
        self.assertEqual(pq.multiply_numbers(3, 4), 12)
        self.assertEqual(pq.multiply_numbers(5, 2), 10)

    # 4
    def test_reverse_string(self):
        self.assertEqual(pq.reverse_string("hello"), "olleh")
        self.assertEqual(pq.reverse_string("python"), "nohtyp")

    # 5
    def test_print_numbers(self):
        captured = StringIO()
        sys.stdout = captured

        pq.print_numbers(3)

        sys.stdout = sys.__stdout__
        self.assertEqual(captured.getvalue().strip().split("\n"), ["1", "2", "3"])

    # 6
    def test_sum_numbers(self):
        self.assertEqual(pq.sum_numbers(5), 15)
        self.assertEqual(pq.sum_numbers(3), 6)

    # 7
    def test_count_vowels(self):
        self.assertEqual(pq.count_vowels("hello"), 2)
        self.assertEqual(pq.count_vowels("Python"), 1)

    # 8
    def test_find_max(self):
        self.assertEqual(pq.find_max([1, 5, 2, 9, 3]), 9)
        self.assertEqual(pq.find_max([10, 20, 5]), 20)

    # 9
    def test_is_palindrome(self):
        self.assertTrue(pq.is_palindrome("racecar"))
        self.assertFalse(pq.is_palindrome("hello"))

    # 10
    def test_count_even_numbers(self):
        self.assertEqual(pq.count_even_numbers([1, 2, 3, 4, 6]), 3)
        self.assertEqual(pq.count_even_numbers([1, 3, 5]), 0)


if __name__ == "__main__":
    unittest.main()