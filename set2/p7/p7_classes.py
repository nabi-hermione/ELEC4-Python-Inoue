# Full Name: Kate Diane Inoue
# Section: IV-BSIT B
# Activity: Set 2 - P7: Student Management System with Classes
# Date: December 6, 2026

# store subject information
class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display_subject(self):
        return f"{self.code} - {self.title}"

# manage student information and grades
class Student:
    def __init__(self, student_id, name, section, subject, grade):
        self.student_id = student_id
        self.name = name
        self.section = section
        self.subject = subject
        self.__grade = 0.0

        self.set_grade(grade)

    # read the private grade
    def get_grade(self):
        return self.__grade

    # update grade only when valid
    def set_grade(self, grade):
        if type(grade) not in (int, float) or not 0 <= grade <= 100:
            print("Invalid grade. Please enter a number from 0 to 100.")
            return False

        self.__grade = float(grade)
        return True

    # update student details
    def update_info(self, name=None, section=None, grade=None):
        if name is not None and name.strip():
            self.name = name.strip()

        if section is not None and section.strip():
            self.section = section.strip()

        if grade is not None:
            self.set_grade(grade)

    # display student information
    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Full Name: {self.name}")
        print(f"Section: {self.section}")
        print(f"Subject: {self.subject.display_subject()}")
        print(f"Grade: {self.get_grade():.2f}")

# organize students under one section
class Section:
    def __init__(self, name):
        self.name = name
        self.students = []

    # add a student to the section
    def add_student(self, student):
        if student.section == self.name:
            self.students.append(student)
        else:
            print(f"Cannot add {student.name}. Section does not match.")

    # display all students in the section
    def display_students(self):
        print(f"\n===== SECTION: {self.name} =====")

        if not self.students:
            print("No students enrolled.")
            return

        for number, student in enumerate(self.students, start=1):
            print(f"\n===== STUDENT {number} =====")
            student.display_info()

        print(f"\nTotal Students: {len(self.students)}")

# create student objects and demonstrate the classes
def main():
    subjects = [
        Subject("LN01_CAP 102", "Capstone Project 2"),
        Subject("LNO1_ELEC3", "Elective 3"),
        Subject("LNO1_ELEC4", "Elective 4"),
        Subject("LNO1_IAS 102", "Information Assurance and Security 2"),
        Subject("LNO1_SA 101", "System Administration"),
        Subject("LNO1_SIA 101", "Systems Integration and Architecture")
    ]
    bsit_section = Section("IV-BSIT B")

    student1 = Student(
        "23-LN-5854", "Kate Diane Inoue",
        "IV-BSIT B", subjects[0], 95
    )

    student2 = Student(
        "23-LN-5855", "Kim Taehyung",
        "IV-BSIT B", subjects[1], 92
    )

    student3 = Student(
        "23-LN-5856", "Kim Namjoon",
        "IV-BSIT B", subjects[2], 94
    )

    # add students to the section
    bsit_section.add_student(student1)
    bsit_section.add_student(student2)
    bsit_section.add_student(student3)

    print("\n===== ORIGINAL STUDENT RECORDS =====")
    bsit_section.display_students()

    # update one student's information
    print("\n===== UPDATE STUDENT INFORMATION =====")
    student2.update_info(name="Kim Tae Hyung", grade=97)
    print("\nStudent information updated successfully!")

    print("\n===== UPDATED STUDENT RECORDS =====")
    bsit_section.display_students()

    # check if invalid grades are rejected
    print("\n===== INVALID GRADE TEST =====")
    student2.set_grade(110)
    print(f"Current Grade: {student2.get_grade():.2f}")

if __name__ == "__main__":
    main()