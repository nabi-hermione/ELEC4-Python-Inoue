# Full Name: Kate Diane Inoue
# Section: IV-BSIT B
# Activity: Set 2 - P8: Inheritance and Polymorphism
# Date: December 6, 2026

# parent class for common personal information
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! I am {self.name}, {self.age} years old.")

# student class inherits attributes from Person
class Student(Person):
    def __init__(self, name, age, student_id, section):
        super().__init__(name, age)
        self.student_id = student_id
        self.section = section

    # override the parent's introduce method
    def introduce(self):
        print(
            f"Hello! I am {self.name}, {self.age} years old. "
            f"I am a student from {self.section} "
            f"with Student ID {self.student_id}."
        )

# test the parent and student classes
def main():
    person = Person("Park Jimin", 30)
    student = Student(
        "Kim Taehyung", 21, "23-LN-5855", "IV-BSIT B"
    )

    print("\n===== PARENT CLASS =====")
    person.introduce()

    print("\n===== STUDENT CLASS =====")
    student.introduce()

if __name__ == "__main__":
    main()