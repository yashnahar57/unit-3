from person import Person
from exceptions import InvalidMarksError


class Student(Person):
    def __init__(self, roll_number, name, department, marks=None):
        super().__init__(name)
        self.__roll_number = roll_number
        self._department = department
        self.__marks = {}
        if marks:
            for subject, value in marks.items():
                self.set_marks(subject, value)

    def get_roll_number(self):
        return self.__roll_number

    def get_department(self):
        return self._department

    def get_marks(self):
        return dict(self.__marks)

    def set_marks(self, subject, value):
        if not isinstance(value, (int, float)) or value < 0 or value > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")
        self.__marks[subject] = float(value)

    def calculate_average(self):
        if len(self.__marks) == 0:
            return 0.0
        return sum(self.__marks.values()) / len(self.__marks)

    def calculate_grade(self):
        average = self.calculate_average()
        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        return "F"

    def display_report(self):
        print("Roll Number:", self.__roll_number)
        print("Name:", self._name)
        print("Department:", self._department)
        for subject, value in self.__marks.items():
            print(subject + ":", value)
        print("Average:", round(self.calculate_average(), 2))
        print("Grade:", self.calculate_grade())


class HonorsStudent(Student):
    def calculate_grade(self):
        average = self.calculate_average()
        if average >= 95:
            return "A+ (Honors)"
        elif average >= 85:
            return "A (Honors)"
        elif average >= 75:
            return "B (Honors)"
        elif average >= 65:
            return "C (Honors)"
        return "F (Honors)"
