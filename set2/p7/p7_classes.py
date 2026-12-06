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


# test the student and subject classes
def main():
    python_subject = Subject("LNO1_ELEC4", "Python Programming")

    student = Student(
        "23-LN-5854",
        "Kate Diane Inoue",
        "IV-BSIT B",
        python_subject,
        95
    )

    print("\n===== ORIGINAL STUDENT INFORMATION =====")
    student.display_info()

    print("\n===== UPDATED STUDENT INFORMATION =====")
    student.update_info(grade=97)
    student.display_info()

    print("\n===== INVALID GRADE TEST =====")
    student.set_grade(110)
    print(f"Current Grade: {student.get_grade():.2f}")

if __name__ == "__main__":
    main()