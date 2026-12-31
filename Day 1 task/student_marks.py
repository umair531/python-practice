"""Student marks tracker: add students, view results, save them to a file."""

import json
from pathlib import Path

FOLDER = Path(__file__).parent  # the folder this script is in
FILE_NAME = FOLDER / "student_marks.json"


def load_students():
    """Read saved students from the file."""
    try:
        with open(FILE_NAME) as file:
            return json.load(file)
    except FileNotFoundError:
        return []  # first run: nothing saved yet
    except json.JSONDecodeError:
        print("The data file is damaged. Starting with an empty list.")
        return []


def save_students(students):
    """Write all students to the file."""
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=2)


def get_result(marks):
    return "Pass" if marks >= 50 else "Fail"


def add_student(students):
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        marks = float(input("Marks (0-100): "))
    except ValueError:
        print("Please enter a number.")
        return
    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
        return
    students.append({"name": name, "marks": marks, "result": get_result(marks)})
    save_students(students)
    print("Saved.")


def show_students(students):
    if not students:
        print("No students yet.")
        return
    total = 0
    for student in students:
        result = get_result(student["marks"])
        print(f"{student['name']}: {student['marks']} ({result})")
        total += student["marks"]
    print(f"Average: {total / len(students):.1f}")


def main():
    students = load_students()
    for student in students:  # add a result to older records
        student["result"] = get_result(student["marks"])
    save_students(students)
    while True:
        choice = input("\n1) Add  2) Show  3) Quit: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            break
        else:
            print("Choose 1, 2 or 3.")


if __name__ == "__main__":
    main()