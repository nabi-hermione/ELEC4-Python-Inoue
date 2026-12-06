# Full Name: Kate Diane Inoue
# Section: IV-BSIT B
# Activity: Set 2 - P5: Student Information File System
# Date: December 6, 2026

import os

FILE_PATH = os.path.join(os.path.dirname(__file__), "students.txt")


# load existing student records from the text file
def load_students():
    students = []

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    try:
                        average = float(data[3])

                        students.append({
                            "id": data[0],
                            "name": data[1],
                            "course_section": data[2],
                            "average": average
                        })

                    except ValueError:
                        continue

    except FileNotFoundError:
        print("No saved records found. Starting with an empty list.")

    return students


# save all student records to the text file
def save_students(students):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course_section']}|{student['average']:.2f}\n"
            )

# add a new student and save the record
def add_student(students):
    print("\n===== ADD STUDENT =====")

    while True:
        student_id = input("Enter student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
        elif any(student["id"] == student_id for student in students):
            print("Student ID already exists.")
        elif "|" in student_id:
            print("Student ID cannot contain '|'.")
        else:
            break

    while True:
        full_name = input("Enter full name: ").strip()

        if full_name and "|" not in full_name:
            break

        print("Please enter a valid full name.")

    while True:
        course_section = input("Enter course/section: ").strip()

        if course_section and "|" not in course_section:
            break

        print("Please enter a valid course/section.")

    while True:
        try:
            average = float(input("Enter general average (0-100): "))

            if not 0 <= average <= 100:
                print("Average must be between 0 and 100.")
                continue

            break

        except ValueError:
            print("Invalid input. Please enter numbers only.")

    students.append({
        "id": student_id,
        "name": full_name,
        "course_section": course_section,
        "average": average
    })

    save_students(students)
    print("\nStudent record added and saved successfully!")

# display all saved student records
def display_students(students):
    print("\n===== ALL STUDENT RECORDS =====")

    if not students:
        print("No student records available.")
        return

    for number, student in enumerate(students, start=1):
        print(f"\nStudent {number}")
        print(f"Student ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['course_section']}")
        print(f"General Average: {student['average']:.2f}")

    print(f"\nTotal Students: {len(students)}")

# search for a student using their ID
def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter student ID to search: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():
            print("\n===== STUDENT FOUND =====")
            print(f"Student ID: {student['id']}")
            print(f"Full Name: {student['name']}")
            print(f"Course/Section: {student['course_section']}")
            print(f"General Average: {student['average']:.2f}")
            return

    print("\nStudent record not found.")

# update student information and save the changes
def update_student(students):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter student ID to update: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():
            print("\n===== CURRENT INFORMATION =====")
            print(f"Student ID: {student['id']}")
            print(f"Full Name: {student['name']}")
            print(f"Course/Section: {student['course_section']}")
            print(f"General Average: {student['average']:.2f}")

            print("\nPress Enter to keep the current information.")

            while True:
                new_name = input("Enter new full name: ").strip()

                if "|" in new_name:
                    print("Full name cannot contain '|'.")
                else:
                    break

            while True:
                new_course = input("Enter new course/section: ").strip()

                if "|" in new_course:
                    print("Course/Section cannot contain '|'.")
                else:
                    break

            while True:
                try:
                    new_average = input(
                        "Enter new general average (0-100): "
                    ).strip()

                    if not new_average:
                        average = student["average"]
                        break

                    average = float(new_average)

                    if not 0 <= average <= 100:
                        print("Average must be between 0 and 100.")
                        continue

                    break

                except ValueError:
                    print("Invalid input. Please enter numbers only.")

            if new_name:
                student["name"] = new_name

            if new_course:
                student["course_section"] = new_course

            student["average"] = average

            save_students(students)
            print("\nStudent record updated and saved successfully!")
            return

    print("\nStudent record not found.")

# display menu and handle user choices
def main():
    students = load_students()

    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print(f"Loaded student records: {len(students)}")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("\nThank you for using the program!")
            break
        else:
            print("\nInvalid choice. Please select from 1 to 5.")

if __name__ == "__main__":
    main()