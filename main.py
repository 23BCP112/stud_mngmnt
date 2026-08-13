import json
from pathlib import Path

DATA_FILE = Path("students.json")


def load_students():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    return "F"


def add_student(students):
    student_id = input("Enter Student ID: ").strip()
    if any(s["id"] == student_id for s in students):
        print("Student ID already exists.")
        return

    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    course = input("Enter Course: ").strip()

    try:
        marks = float(input("Enter Marks (0-100): "))
        if not 0 <= marks <= 100:
            raise ValueError
    except ValueError:
        print("Please enter valid marks between 0 and 100.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    })
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n" + "=" * 75)
    print(f"{'ID':<12}{'Name':<20}{'Age':<8}{'Course':<20}{'Marks':<10}")
    print("=" * 75)
    for s in students:
        print(f"{s['id']:<12}{s['name']:<20}{s['age']:<8}{s['course']:<20}{s['marks']:<10.1f}")
    print("=" * 75)


def search_student(students):
    student_id = input("Enter Student ID to search: ").strip()
    for s in students:
        if s["id"] == student_id:
            print("\nStudent Found")
            for key, value in s.items():
                print(f"{key.title():<10}: {value}")
            print(f"{'Grade':<10}: {get_grade(s['marks'])}")
            return
    print("Student not found.")


def update_student(students):
    student_id = input("Enter Student ID to update: ").strip()
    for s in students:
        if s["id"] == student_id:
            name = input(f"Name [{s['name']}]: ").strip()
            age = input(f"Age [{s['age']}]: ").strip()
            course = input(f"Course [{s['course']}]: ").strip()
            marks_input = input(f"Marks [{s['marks']}]: ").strip()

            if name:
                s["name"] = name
            if age:
                s["age"] = age
            if course:
                s["course"] = course
            if marks_input:
                try:
                    marks = float(marks_input)
                    if not 0 <= marks <= 100:
                        raise ValueError
                    s["marks"] = marks
                except ValueError:
                    print("Invalid marks. Update cancelled.")
                    return

            save_students(students)
            print("Student updated successfully.")
            return
    print("Student not found.")


def delete_student(students):
    student_id = input("Enter Student ID to delete: ").strip()
    for i, student in enumerate(students):
        if student["id"] == student_id:
            students.pop(i)
            save_students(students)
            print("Student deleted successfully.")
            return
    print("Student not found.")


def calculate_result(students):
    student_id = input("Enter Student ID: ").strip()
    for s in students:
        if s["id"] == student_id:
            print("\n===== RESULT =====")
            print(f"Student ID : {s['id']}")
            print(f"Name       : {s['name']}")
            print(f"Marks      : {s['marks']:.1f}")
            print(f"Percentage : {s['marks']:.1f}%")
            print(f"Grade      : {get_grade(s['marks'])}")
            print("==================")
            return
    print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n========================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("========================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Result")
        print("7. Exit")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            calculate_result(students)
        elif choice == "7":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
