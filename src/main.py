from academic_system import AcademicSystem
from exceptions import InvalidMarksError, StudentNotFoundError, DuplicateStudentError


def show_menu():
    print()
    print("===== ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add student")
    print("2. Search student")
    print("3. Enter or update marks")
    print("4. Delete student")
    print("5. Record attendance")
    print("6. Attendance report")
    print("7. All student reports")
    print("8. Class average")
    print("9. Exit")


def main():
    system = AcademicSystem()
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                roll = input("Roll number: ").strip()
                name = input("Name: ").strip().title()
                department = input("Department: ").strip().upper()
                honors = input("Honors student? (yes/no): ").strip().lower() == "yes"
                system.add_student(roll, name, department, honors)
                print("Student added.")
            elif choice == "2":
                system.search_student(input("Roll number: ").strip()).display_report()
            elif choice == "3":
                roll = input("Roll number: ").strip()
                subject = input("Subject (maths/science/english): ").strip().lower()
                marks = float(input("Marks: "))
                system.update_student(roll, subject, marks)
                print("Marks saved.")
            elif choice == "4":
                system.delete_student(input("Roll number: ").strip())
                print("Student deleted.")
            elif choice == "5":
                roll = input("Roll number: ").strip()
                present = input("Present? (yes/no): ").strip().lower() == "yes"
                system.record_attendance(roll, present)
                print("Attendance recorded.")
            elif choice == "6":
                system.attendance_report()
            elif choice == "7":
                system.all_reports()
            elif choice == "8":
                print("Class average:", round(system.class_average(), 2))
            elif choice == "9":
                system.save()
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Enter a number from 1 to 9.")
        except InvalidMarksError as error:
            print("Error:", error)
        except StudentNotFoundError as error:
            print("Error:", error)
        except DuplicateStudentError as error:
            print("Error:", error)
        except ValueError:
            print("Error: please enter a valid number.")


main()
