import csv
import os

from student import Student, HonorsStudent
from attendance import Attendance

BASE_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDENT_FILE = os.path.join(BASE_FOLDER, "data", "students.csv")
ATTENDANCE_FILE = os.path.join(BASE_FOLDER, "data", "attendance.csv")
SUBJECTS = ["maths", "science", "english"]


class FileHandler:
    def save_students(self, students):
        try:
            with open(STUDENT_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["roll", "name", "department", "type"] + SUBJECTS)
                for student in students.values():
                    marks = student.get_marks()
                    kind = "honors" if isinstance(student, HonorsStudent) else "regular"
                    row = [student.get_roll_number(), student.get_name(), student.get_department(), kind]
                    for subject in SUBJECTS:
                        row.append(marks.get(subject, ""))
                    writer.writerow(row)
        except OSError:
            print("Could not save student file.")

    def load_students(self):
        students = {}
        try:
            with open(STUDENT_FILE, "r") as file:
                for row in csv.DictReader(file):
                    marks = {}
                    for subject in SUBJECTS:
                        if row[subject] != "":
                            marks[subject] = float(row[subject])
                    if row["type"] == "honors":
                        student = HonorsStudent(row["roll"], row["name"], row["department"], marks)
                    else:
                        student = Student(row["roll"], row["name"], row["department"], marks)
                    students[row["roll"]] = student
        except FileNotFoundError:
            print("Student file not found. Starting empty.")
        except (ValueError, KeyError):
            print("Student file has wrong data.")
        return students

    def save_attendance(self, attendance):
        try:
            with open(ATTENDANCE_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["roll", "total_classes", "attended"])
                for item in attendance.values():
                    writer.writerow([item.roll_number, item.total_classes, item.attended])
        except OSError:
            print("Could not save attendance file.")

    def load_attendance(self):
        attendance = {}
        try:
            with open(ATTENDANCE_FILE, "r") as file:
                for row in csv.DictReader(file):
                    attendance[row["roll"]] = Attendance(
                        row["roll"], int(row["total_classes"]), int(row["attended"])
                    )
        except FileNotFoundError:
            print("Attendance file not found. Starting empty.")
        except (ValueError, KeyError):
            print("Attendance file has wrong data.")
        return attendance
