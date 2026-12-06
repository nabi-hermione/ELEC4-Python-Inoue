# ELEC 4 – Python Programming Activities

## Prepared By:

**Kate Diane Inoue**
- IV-BSIT B
- LN01_ELEC4 – Elective 4 (Special Topics on Web and Mobile 2)

## Activities

| Activity | Description | Folder |
|---|---|---|
| Set 1 - P1: Student Grade Calculator | A Python program that accepts and validates grades for six subjects, calculates the average, identifies the highest and lowest grades, and determines the student's pass/fail status. | [P1 - Student Grade Calculator](set1/p1/) |
| Set 1 - P2: Custom Module | A Python program that uses a custom module to calculate the average, highest and lowest grades, and determine the student's pass/fail status. It also displays the report date and time. | [P2 - Custom Module](set1/p2/) |
| Set 1 - P3: Student Record Manager | A Python program that adds, removes, searches, and displays student names. It uses a List to store student names and a Set to prevent duplicate entries. | [P3 - Student Record Manager](set1/p3/) |
| Set 1 - P4: Safe Menu Program | A menu-driven Python program that performs division, reads file contents, and handles invalid numbers, division by zero, missing files, and invalid menu selections. | [P4 - Safe Menu Program](set1/p4/) |
| Set 2 - P5: Student Information File System | A menu-driven program that loads, adds, displays, searches, and updates student records, with input validation and persistent storage in `students.txt`. | [P5 - Student Information File System](set2/p5/) |
| Set 2 - P6: Recursion Toolkit | A Python toolkit with recursive functions for factorial, Fibonacci, number summation, and searching a list. | [P6 - Recursion Toolkit](set2/p6/) |
| Set 2 - P7: Student Management System with Classes | A class-based system using Student, Subject, and Section objects to organize records, update student information, and validate a private grade attribute. | [P7 - Student Management System with Classes](set2/p7/) |
| Set 2 - P8: Inheritance and Polymorphism | A Python program demonstrating inheritance, `super()`, method overriding, and polymorphism with Person, Student, and Teacher classes. | [P8 - Inheritance and Polymorphism](set2/p8/) |

## How to Run

Before running any activity:

1. Open the repository folder in Visual Studio Code.
2. Open the terminal using CMD.
3. Make sure the terminal is in the repository's root directory.

### Set 1 - P1: Student Grade Calculator

Execute the following command:

```cmd
python set1/p1/p1_grade_calculator.py
```

Follow the menu instructions to enter grades and view the results.

### Set 1 - P2: Custom Module

Execute the following command:

```cmd
python set1/p2/p2_main.py
```

Enter the grades for each subject. Make sure `p2_main.py` and `student_utils.py` remain in the same folder.

### Set 1 - P3: Student Record Manager

Execute the following command:

```cmd
python set1/p3/p3_record_manager.py
```

Use the menu to add, remove, search, and display student names.

### Set 1 - P4: Safe Menu Program

Execute the following command:

```cmd
python set1/p4/p4_exceptions.py
```

Use the menu to test the division operation, file reading, and exception handling.

### Set 2 - P5: Student Information File System

Execute the following command:

```cmd
python set2/p5/p5_file_system.py
```

Use the menu to add, display, search, and update student records. The program reads and saves the records in `set2/p5/students.txt`, including after the program is closed and reopened.

### Set 2 - P6: Recursion Toolkit

Execute the following command:

```cmd
python set2/p6/p6_recursion.py
```

Choose one of the four recursive functions: factorial, Fibonacci, sum of numbers, or recursive search.

### Set 2 - P7: Student Management System with Classes

Execute the following command:

```cmd
python set2/p7/p7_classes.py
```

The program displays three students in a section, updates one student's information, and demonstrates invalid grade rejection using a private attribute.

### Set 2 - P8: Inheritance and Polymorphism

Execute the following command:

```cmd
python set2/p8/p8_inheritance.py
```

The program demonstrates the different `introduce()` outputs of Person, Student, and Teacher objects using inheritance, method overriding, and polymorphism.

## Screenshots

### Set 1 - P1: Student Grade Calculator

The screenshot below shows the program execution and its output.

![Set 1 - P1 Screenshot](set1/p1/screenshots/set%201-%20P1.png)

### Set 1 - P2: Custom Module

**Passing Result**

![P2 Passed Screenshot](set1/p2/screenshots/p2_passed.png)

**Failing Result**

![P2 Failed Screenshot](set1/p2/screenshots/p2_failed.png)

### Set 1 - P3: Student Record Manager

**Adding Students**

![P3 Add Student Screenshot 1](set1/p3/screenshots/p3_add_1.png)

![P3 Add Student Screenshot 2](set1/p3/screenshots/p3_add_2.png)

**Duplicate Prevention**

![P3 Duplicate Prevention Screenshot](set1/p3/screenshots/p3_duplicate_prevention.png)

**Searching and Removing Students**

![P3 Search and Remove Screenshot](set1/p3/screenshots/p3_search_and_remove.png)

**Displaying All Students**

![P3 Display All Students Screenshot](set1/p3/screenshots/p3_display_all.png)

### Set 1 - P4: Safe Menu Program

**Invalid Number**

![P4 Invalid Number Screenshot](set1/p4/screenshots/p4_invalid_number.png)

**Division by Zero**

![P4 Division by Zero Screenshot](set1/p4/screenshots/p4_division_zero.png)

**Missing File**

![P4 Missing File Screenshot](set1/p4/screenshots/p4_missing_file.png)

**Invalid Menu Choice**

![P4 Invalid Menu Choice Screenshot](set1/p4/screenshots/p4_invalid_menu.png)

### Set 2 - P5: Student Information File System

**Five Saved Student Records**

![P5 Five Student Records](set2/p5/screenshots/p5_five_student_records.png)

**Records Retained After Restart**

![P5 Records Persist After Restart](set2/p5/screenshots/p5_records_persist_after_restart.png)

**Search Student by ID**

![P5 Search Student](set2/p5/screenshots/p5_search_student.png)

**Update Student Information**

![P5 Update Student](set2/p5/screenshots/p5_update_student.png)

**Updated Student Records File**

![P5 Updated File](set2/p5/screenshots/p5_updated_file.png)

### Set 2 - P6: Recursion Toolkit

**Factorial**

![P6 Factorial](set2/p6/screenshots/p6_factorial.png)

**Fibonacci**

![P6 Fibonacci](set2/p6/screenshots/p6_fibonacci.png)

**Sum Numbers**

![P6 Sum Numbers](set2/p6/screenshots/p6_sum_numbers.png)

**Recursive Search**

![P6 Recursive Search](set2/p6/screenshots/p6_recursive_search.png)

### Set 2 - P7: Student Management System with Classes

**Original Student Records**

![P7 Original Students](set2/p7/screenshots/p7_original_students.png)

**Updated Student Records**

![P7 Updated Students](set2/p7/screenshots/p7_updated_students.png)

**Invalid Grade Validation**

![P7 Invalid Grade](set2/p7/screenshots/p7_invalid_grade.png)

### Set 2 - P8: Inheritance and Polymorphism

**Inheritance and Polymorphism Program Output**

![P8 Inheritance and Polymorphism](set2/p8/screenshots/p8_inheritance_polymorphism.png)