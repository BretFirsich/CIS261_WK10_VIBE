# Bret Firsich
# CIS261
# WK10 VIBE Coding

from typing import TypedDict


GRADE_FILE = "student_grades.txt"


class Student(TypedDict):
    name: str
    student_id: str
    test1: float
    test2: float
    test3: float
    average: float
    grade: str


def calculate_average(test1: float, test2: float, test3: float) -> float:
    return round((test1 + test2 + test3) / 3, 2)


def calculate_grade(average: float) -> str:
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students() -> list[Student]:
    students: list[Student] = []
    try:
        with open(GRADE_FILE, "r", encoding="utf-8") as grade_file:
            for line_number, line in enumerate(grade_file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id, test1_text, test2_text, test3_text, average_text, grade = fields
                try:
                    test1, test2, test3 = (
                        float(test1_text),
                        float(test2_text),
                        float(test3_text),
                    )
                    float(average_text)
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}: scores must be numbers.")
                    continue

                if (
                    not name.strip()
                    or not student_id.strip()
                    or any(score < 0 or score > 100 for score in (test1, test2, test3))
                    or grade not in {"A", "B", "C", "D", "F"}
                ):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                average = calculate_average(test1, test2, test3)
                students.append(
                    {
                        "name": name,
                        "student_id": student_id,
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": calculate_grade(average),
                    }
                )
    except FileNotFoundError:
        pass
    except OSError as error:
        print(f"Could not load {GRADE_FILE}: {error}")
    return students


def save_students(students: list[Student]) -> bool:
    try:
        with open(GRADE_FILE, "w", encoding="utf-8") as grade_file:
            for student in students:
                grade_file.write(
                    f"{student['name']}|{student['student_id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save {GRADE_FILE}: {error}")
        return False
    return True


def get_score(prompt: str) -> float:
    while True:
        try:
            score = float(input(prompt))
        except ValueError:
            print("Enter a numeric score from 0 to 100.")
            continue
        if 0 <= score <= 100:
            return score
        print("Score must be from 0 to 100.")


def add_student(students: list[Student]) -> None:
    name = input("Student name: ").strip()
    while not name:
        print("Name cannot be blank.")
        name = input("Student name: ").strip()

    student_id = input("Student ID: ").strip()
    while not student_id:
        print("ID cannot be blank.")
        student_id = input("Student ID: ").strip()

    test1 = get_score("Test 1 score (0-100): ")
    test2 = get_score("Test 2 score (0-100): ")
    test3 = get_score("Test 3 score (0-100): ")
    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    students.append(
        {
            "name": name,
            "student_id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": grade,
        }
    )
    print(f"Added {name}. Average: {average:.2f}, grade: {grade}")


def display_students(students: list[Student]) -> None:
    if not students:
        print("No student records found.")
        return

    print(f"\n{'Name':<24} {'ID':<14} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>9} {'Grade':>6}")
    print("-" * 83)
    for student in students:
        print(
            f"{student['name']:<24} {student['student_id']:<14} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>6}"
        )


def search_students(students: list[Student]) -> None:
    search_name = input("Enter a name to search for: ").strip().casefold()
    matches = [
        student for student in students if search_name in student["name"].casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print("No students matched that name.")


def display_statistics(students: list[Student]) -> None:
    if not students:
        print("No student records available for statistics.")
        return

    class_average = sum(student["average"] for student in students) / len(students)
    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    print(f"Number of students: {len(students)}")
    print(f"Class average: {class_average:.2f}")
    print(f"Highest average: {highest['name']} ({highest['average']:.2f})")
    print(f"Lowest average: {lowest['name']} ({lowest['average']:.2f})")


def display_menu() -> None:
    print("\nStudent Grade Calculator")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search students by name")
    print("4. Display class statistics")
    print("5. Save and exit (or press ESC)")


def main() -> None:
    students = load_students()
    if students:
        print(f"Loaded {len(students)} student record(s) from {GRADE_FILE}.")

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5" or choice == "\x1b" or choice.casefold() == "esc":
            if save_students(students):
                print(f"Records saved to {GRADE_FILE}. Goodbye.")
                return
        else:
            print("Invalid option. Choose 1-5 or press ESC to save and exit.")


if __name__ == "__main__":
    main()
