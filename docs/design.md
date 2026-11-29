# Student Academic Management System - Design Documents

## 1. Problem Statement
Schools keep student marks and attendance on paper. This makes searching, averages and reports slow. This project builds a Python program using OOP that stores students, marks and attendance in CSV files and prints reports.

## 2. Problem Analysis
- Student records: roll number, name, department
- Marks management: marks for each subject, average, grade
- Attendance: classes held, classes attended, percentage
- Reports: report for each student, class average

## 3. Class Diagram
```mermaid
classDiagram
    class Person {
        #name
        +get_name()
        +display_report()*
    }
    class Student {
        -roll_number
        #department
        -marks
        +set_marks()
        +get_marks()
        +calculate_average()
        +calculate_grade()
        +display_report()
    }
    class HonorsStudent {
        +calculate_grade()
    }
    class Attendance {
        +roll_number
        +total_classes
        +attended
        +record()
        +percentage()
    }
    class Subject {
        +code
        +name
    }
    class FileHandler {
        +save_students()
        +load_students()
        +save_attendance()
        +load_attendance()
    }
    class AcademicSystem {
        +add_student()
        +search_student()
        +update_student()
        +delete_student()
        +record_attendance()
        +class_average()
    }
    Person <|-- Student
    Student <|-- HonorsStudent
    AcademicSystem o-- Student
    AcademicSystem o-- Attendance
    AcademicSystem --> FileHandler
    Student --> Subject
```

## 4. OOP Concepts Used
| Concept | Where |
|---|---|
| Constructor | `__init__` in every class |
| Encapsulation | private `__roll_number` and `__marks` in Student |
| Inheritance | Student extends Person, HonorsStudent extends Student |
| Polymorphism | `calculate_grade()` is different in HonorsStudent |
| Abstraction | Person is an abstract class with `display_report()` |

## 5. Flowcharts

### Add Student
```mermaid
flowchart TD
    A([Start]) --> B[Enter roll, name, department]
    B --> C{Roll exists?}
    C -- Yes --> D[Show duplicate error] --> Z([End])
    C -- No --> E[Create Student object]
    E --> F[Save to CSV]
    F --> G[Show success] --> Z
```

### Search Student
```mermaid
flowchart TD
    A([Start]) --> B[Enter roll number]
    B --> C{Roll in records?}
    C -- No --> D[Show not found error] --> Z([End])
    C -- Yes --> E[Display student report] --> Z
```

### Calculate Grade
```mermaid
flowchart TD
    A([Start]) --> B[Get all marks]
    B --> C[Average = sum / count]
    C --> D{Average >= 90?}
    D -- Yes --> E[A+]
    D -- No --> F{>= 80?}
    F -- Yes --> G[A]
    F -- No --> H{>= 70?}
    H -- Yes --> I[B]
    H -- No --> J{>= 60?}
    J -- Yes --> K[C]
    J -- No --> L{>= 50?}
    L -- Yes --> M[D]
    L -- No --> N[F]
    E --> Z([End])
    G --> Z
    I --> Z
    K --> Z
    M --> Z
    N --> Z
```

### Attendance Tracking
```mermaid
flowchart TD
    A([Start]) --> B[Enter roll number]
    B --> C{Student exists?}
    C -- No --> D[Show error] --> Z([End])
    C -- Yes --> E[Ask present or absent]
    E --> F[total_classes + 1]
    F --> G{Present?}
    G -- Yes --> H[attended + 1]
    G -- No --> I[Skip]
    H --> J[Save to CSV]
    I --> J --> Z
```

## 6. Pseudocode

### Add Student
```
START
  INPUT roll, name, department
  IF roll already in students
      RAISE DuplicateStudentError
  CREATE Student
  ADD to students
  CREATE Attendance for roll
  SAVE files
END
```

### Set Marks
```
START
  INPUT subject, value
  IF value < 0 OR value > 100
      RAISE InvalidMarksError
  STORE value in marks[subject]
END
```

### Calculate Average
```
START
  IF marks is empty RETURN 0
  total = sum of all marks
  RETURN total / number of subjects
END
```

### Record Attendance
```
START
  FIND student by roll
  total_classes = total_classes + 1
  IF present THEN attended = attended + 1
  SAVE files
END
```

## 7. Exception Handling Report
| Situation | Exception | Handling |
|---|---|---|
| Marks below 0 or above 100 | InvalidMarksError | Message shown, marks not stored |
| Roll number not found | StudentNotFoundError | Message shown, menu continues |
| Duplicate roll number | DuplicateStudentError | Message shown, student not added |
| Text typed instead of number | ValueError | Message shown, menu continues |
| Missing CSV file | FileNotFoundError | System starts with empty records |
| Wrong data in CSV | ValueError / KeyError | Message shown, empty records |
| File cannot be written | OSError | Message shown |

## 8. Testing Report

### Functional Testing
| No | Test | Input | Expected | Result |
|---|---|---|---|---|
| 1 | Average | 80, 60 | 70 | Pass |
| 2 | Grade | 92 | A+ | Pass |
| 3 | Honors grade | 80 | B (Honors) | Pass |
| 4 | Attendance | 1 present, 1 absent | 50% | Pass |
| 5 | Add student | new roll | Added and saved | Pass |
| 6 | Delete student | existing roll | Removed | Pass |

### Exception Testing
| No | Test | Input | Expected | Result |
|---|---|---|---|---|
| 1 | Marks too high | 101 | InvalidMarksError | Pass |
| 2 | Marks negative | -1 | InvalidMarksError | Pass |
| 3 | Unknown roll | 999 | Not found message | Pass |
| 4 | Duplicate roll | 101 | Duplicate message | Pass |
| 5 | Text as marks | abc | Number error | Pass |

### Boundary Testing
Marks 0 and 100 are accepted. Marks -1 and 101 are rejected.

### User Testing
Add screenshots of the program running in the `docs` folder.
