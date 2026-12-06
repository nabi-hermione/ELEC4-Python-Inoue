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


# start the student information system
def main():
    students = load_students()

    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print(f"Loaded student records: {len(students)}")


if __name__ == "__main__":
    main()