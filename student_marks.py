"""Student marks tracker: add students, view results, save them to a file."""

import json

FILE_NAME = "students.json"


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
    students.append({"name": name, "marks": marks})  # a dictionary in a list
    save_students(students)
    print("Saved.")


def show_students(students):
    if not students:
        print("No students yet.")
        return
    total = 0
    for student in students:
        result = "Pass" if student["marks"] >= 50 else "Fail"
        print(f"{student['name']}: {student['marks']} ({result})")
        total += student["marks"]
    print(f"Average: {total / len(students):.1f}")


def main():
    students = load_students()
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
