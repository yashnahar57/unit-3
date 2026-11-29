import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from student import Student, HonorsStudent
from attendance import Attendance
from exceptions import InvalidMarksError


class TestStudent(unittest.TestCase):
    def test_average(self):
        s = Student("1", "Test", "CSE", {"maths": 80, "science": 60})
        self.assertEqual(s.calculate_average(), 70)

    def test_grade(self):
        s = Student("1", "Test", "CSE", {"maths": 92})
        self.assertEqual(s.calculate_grade(), "A+")

    def test_honors_grade(self):
        s = HonorsStudent("1", "Test", "CSE", {"maths": 80})
        self.assertEqual(s.calculate_grade(), "B (Honors)")

    def test_invalid_marks(self):
        s = Student("1", "Test", "CSE")
        with self.assertRaises(InvalidMarksError):
            s.set_marks("maths", 101)
        with self.assertRaises(InvalidMarksError):
            s.set_marks("maths", -1)

    def test_boundary_marks(self):
        s = Student("1", "Test", "CSE")
        s.set_marks("maths", 0)
        s.set_marks("science", 100)
        self.assertEqual(s.calculate_average(), 50)


class TestAttendance(unittest.TestCase):
    def test_percentage(self):
        a = Attendance("1")
        a.record(True)
        a.record(False)
        self.assertEqual(a.percentage(), 50)

    def test_empty(self):
        self.assertEqual(Attendance("1").percentage(), 0)


if __name__ == "__main__":
    unittest.main()
