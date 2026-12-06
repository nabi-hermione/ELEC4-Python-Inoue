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

# teacher class inherits attributes from Person
class Teacher(Person):
    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    # override the parent's introduce method
    def introduce(self):
        print(
            f"Good day! I am {self.name}, {self.age} years old. "
            f"I teach {self.subject} under the {self.department} department."
        )

# demonstrate inheritance and polymorphism
def main():
    person = Person("Park Jimin", 30)

    student1 = Student(
        "Kim Taehyung", 21, "23-LN-5855", "IV-BSIT B"
    )

    student2 = Student(
        "Kate Diane Inoue", 22, "23-LN-5854", "IV-BSIT B"
    )

    teacher1 = Teacher(
        "Kim Jennie", 35, "Information Assurance and Security 2", "IT"
    )

    teacher2 = Teacher(
        "Lalisa Manoban", 40, "System Administration", "IT"
    )

    print("\n===== INHERITANCE AND POLYMORPHISM =====")

    # call introduce on different types of objects
    people = [person, student1, student2, teacher1, teacher2]

    for person in people:
        person.introduce()

if __name__ == "__main__":
    main()

# Ang inheritance ginamit para magamit ng Student at Teacher classes
# ang common attributes na name at age mula sa Person class.
# Ginamit ko ang super().__init__() para ma-initialize ang attributes ng parent class.
# In-override ko ang introduce() method para magkaroon ng sariling output ang bawat child class.
# Ang polymorphism naman naipakita sa paggamit ng isang list na may different objects,
# kung saan tinatawag ang introduce() method sa loop kahit magkakaiba ang output nila.