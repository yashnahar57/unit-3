from student import Student, HonorsStudent
from attendance import Attendance
from file_handler import FileHandler
from exceptions import StudentNotFoundError, DuplicateStudentError


class AcademicSystem:
    def __init__(self):
        self.file_handler = FileHandler()
        self.students = self.file_handler.load_students()
        self.attendance = self.file_handler.load_attendance()

    def add_student(self, roll_number, name, department, honors=False):
        if roll_number in self.students:
            raise DuplicateStudentError("Roll number already exists")
        if honors:
            student = HonorsStudent(roll_number, name, department)
        else:
            student = Student(roll_number, name, department)
        self.students[roll_number] = student
        self.attendance[roll_number] = Attendance(roll_number)
        self.save()

    def search_student(self, roll_number):
        if roll_number not in self.students:
            raise StudentNotFoundError("No student with roll number " + roll_number)
        return self.students[roll_number]

    def update_student(self, roll_number, subject, marks):
        student = self.search_student(roll_number)
        student.set_marks(subject, marks)
        self.save()

    def delete_student(self, roll_number):
        self.search_student(roll_number)
        del self.students[roll_number]
        if roll_number in self.attendance:
            del self.attendance[roll_number]
        self.save()

    def record_attendance(self, roll_number, present):
        self.search_student(roll_number)
        if roll_number not in self.attendance:
            self.attendance[roll_number] = Attendance(roll_number)
        self.attendance[roll_number].record(present)
        self.save()

    def attendance_report(self):
        for roll_number, student in self.students.items():
            item = self.attendance.get(roll_number, Attendance(roll_number))
            print(roll_number, student.get_name(), round(item.percentage(), 1), "%")

    def all_reports(self):
        for student in self.students.values():
            student.display_report()
            print("-" * 30)

    def class_average(self):
        if len(self.students) == 0:
            return 0.0
        total = sum(s.calculate_average() for s in self.students.values())
        return total / len(self.students)

    def save(self):
        self.file_handler.save_students(self.students)
        self.file_handler.save_attendance(self.attendance)
