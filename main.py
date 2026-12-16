from abc import ABC, abstractmethod


# Abstract Class
class Person(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display(self):
        pass


# Student Class
class Student(Person):

    def __init__(self, roll_no, name, age, marks):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

    def display(self):
        print("----- Student Details -----")
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.__marks)


# Teacher Class
class Teacher(Person):

    def __init__(self, teacher_id, name, age, salary):
        super().__init__(name, age)
        self.teacher_id = teacher_id
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    def display(self):
        print("----- Teacher Details -----")
        print("Teacher ID:", self.teacher_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.__salary)

students = []
teachers = []
try:
    with open("students.txt", "r") as file:

        for line in file:

            data = line.strip().split(",")

            student = Student(
                int(data[0]),
                data[1],
                int(data[2]),
                int(data[3])
            )

            students.append(student)

except FileNotFoundError:
    pass

while True:
    print("\n===== College Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Add Teacher")
    print("4. View Teachers")
    print("5. Search Student")
    print("6. Update Student")
    print("7. Delete Student")
    print("8. Search Teacher")
    print("9. Update Teacher")
    print("10. Delete Teacher")
    print("11. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input. Please enter a number.")
        continue


    #add student
    if choice == 1:

        #roll number input validation
        while True:
            try:
                roll_no = int(input("Enter Student Roll No: "))
        
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
                continue

            if roll_no <= 0:
                print("Roll Number must be positive.")
                continue

            roll_exists = False

            for student in students:
                if student.roll_no == roll_no:
                    roll_exists = True
                    break

            if roll_exists:
                    print("Roll number already exists.")
                    continue

            break

        # name input validation
        while True:
            name = input("Enter Student Name: ").strip()

            if name:
                break

            print("Name cannot be empty.")

        # age input validation
        while True:
            try:
                age = int(input("Enter Student Age: "))

                if age > 0:
                    break

                print("Age must be greater than 0.")

            except ValueError:
                print("Please enter a valid number.")

        # marks input validation
        while True:
            try:
                marks = int(input("Enter Student Marks: "))

                if 0 <= marks <= 100:
                    break

                print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

        student = Student(roll_no, name, age, marks)

        students.append(student)

        with open("students.txt", "a") as file:
            file.write(
                 f"{student.roll_no},{student.name},{student.age},{student.get_marks()}\n"
        )
        print("Student added successfully!")


    #view students
    elif choice == 2:

        if not students:
            print("No students found.")

        else:
            for student in students:
                student.display()


    #add teacher
    elif choice == 3:

        # teacher ID input validation
        while True:

            try:
                teacher_id = int(input("Enter Teacher ID: "))
        
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
                continue

            if teacher_id <= 0:
                print("Teacher ID must be positive.")
                continue

            id_exists = False

            for teacher in teachers:
                if teacher.teacher_id == teacher_id:
                    id_exists = True
                    break

            if id_exists:
                    print("Teacher ID already exists.")
                    continue

            break

        # name input validation
        while True:

            name = input("Enter Teacher Name: ").strip()

            if name:
                break

            print("Name cannot be empty.")


        # age input validation
        while True:
            try:
                age = int(input("Enter Teacher Age: "))

                if age > 0:
                    break

                print("Age must be greater than 0.")

            except ValueError:
                print("Please enter a valid number.")

        # salary input validation
        while True:
            try:
                salary = int(input("Enter Teacher Salary: "))

                if salary > 0:
                    break

                print("Salary must be positive.")

            except ValueError:
                print("Please enter a valid number.")

        teacher = Teacher(teacher_id, name, age, salary)

        teachers.append(teacher)

        with open("teachers.txt", "a") as file:
            file.write(
                f"{teacher.teacher_id},{teacher.name},{teacher.age},{teacher.get_salary()}\n"
            )
        print("Teacher added successfully!")

    #view teachers
    elif choice == 4:

        if not teachers:
            print("No teachers found.")

        else:
            for teacher in teachers:
                teacher.display()

    #search student
    elif choice == 5:

        try:
            search_roll_no = int(input("enter the Roll No of the student to search: "))
        except ValueError:
            print("Invalid input. Please enter a valid roll number.")
            continue

        found = False

        for student in students:
            if student.roll_no == search_roll_no:
                student.display()
                found = True
                break
        if not found:
            print("student not found")

    #update student
    elif choice == 6:

        try:
            update_student_roll_no = int(input("Enter the roll no of student to update: "))
        except ValueError:
            print("Invalid input. Please enter a valid roll number.")
            continue

        found = False 

        for student in students:
            if student.roll_no == update_student_roll_no:

                # name input validation
                while True:
                    new_name = input("Enter new name: ").strip()

                    if new_name:
                        break

                    print("Name cannot be empty.")

                # age input validation
                while True:
                    try:
                        new_age = int(input("Enter Student new Age: "))

                        if new_age > 0:
                            break

                        print("Age must be greater than 0.")

                    except ValueError:
                        print("Please enter a valid number.")

                # marks input validation
                while True:
                    try:
                        new_marks = int(input("Enter Student new Marks: "))

                        if 0 <= new_marks <= 100:
                            break

                        print("Marks must be between 0 and 100.")

                    except ValueError:
                        print("Please enter a valid number.")

      

                student.name = new_name
                student.age = new_age
                student.set_marks(new_marks)

                with open("students.txt", "w") as file:

                    for s in students:

                        file.write(
                            f"{s.roll_no},{s.name},{s.age},{s.get_marks()}\n"
            )

                print("Student details updated successfully!")
                found = True
                break

        if not found:
            print("Student not found.")

    #delete student
    elif choice == 7:
                
        try:
            delete_student_roll_no = int(input("Enter student roll no: "))
        except ValueError:
            print("Invalid input. Please enter a valid roll number.")
            continue

        found = False

        for student in students:

            if student.roll_no == delete_student_roll_no:

                students.remove(student)

                with open("students.txt", "w") as file:

                    for s in students:

                        file.write(
                            f"{s.roll_no},{s.name},{s.age},{s.get_marks()}\n"
                        )

                print("Student deleted successfully!")

                found = True

                break

        if not found:
            print("Student not found.")
    

    #search teacher
    elif choice == 8:

        try:
            search_teacher_id = int(input("Enter the ID of the teacher to search: "))
        except ValueError:
            print("Invalid input. Please enter a valid teacher ID.")
            continue

        found = False

        for teacher in teachers:
            if teacher.teacher_id == search_teacher_id:
                teacher.display()
                found = True
                break
        if not found:
            print("Teacher not found.")

    #update teacher
    elif choice == 9:

        try:
            update_teacher_id = int(input("Enter the ID of the teacher to update: "))
        except ValueError:
            print("Invalid input. Please enter a valid teacher ID.")
            continue

        found = False

        for teacher in teachers:
            if teacher.teacher_id == update_teacher_id:

                # name input validation
                while True:
                    new_name = input("Enter new name: ").strip()

                    if new_name:
                        break

                    print("Name cannot be empty.")

                # age input validation
                while True:
                    try:
                        new_age = int(input("Enter Teacher new Age: "))

                        if new_age > 0:
                            break

                        print("Age must be greater than 0.")

                    except ValueError:
                        print("Please enter a valid number.")
                #salary input validation
                while True:
                    try:
                        new_salary = int(input("Enter Teacher new Salary: "))

                        if new_salary > 0:
                            break

                        print("Salary must be positive.")

                    except ValueError:
                        print("Please enter a valid number.")

                teacher.name = new_name
                teacher.age = new_age
                teacher.set_salary(new_salary)

                with open("teachers.txt", "w") as file:
                    for t in teachers:
                        file.write(f"{t.teacher_id},{t.name},{t.age},{t.get_salary()}\n")    
                
                print("Teacher details updated successfully!")
                found = True
                break

        if not found:
            print("Teacher not found.")
    
    
    #delete teacher
    elif choice == 10:

        try:
            delete_teacher_id = int(input("Enter the ID of the teacher to delete: "))
        except ValueError:
            print("Invalid input. Please enter a valid teacher ID.")
            continue

        found = False

        for teacher in teachers:

            if teacher.teacher_id == delete_teacher_id:

                teachers.remove(teacher)

                with open("teachers.txt", "w") as file:

                    for t in teachers:
                        file.write(f"{t.teacher_id},{t.name},{t.age},{t.get_salary()}\n")

                print("Teacher deleted successfully!")

                found = True

                break

        if not found:
            print("Teacher not found.")

         
        
    elif choice == 11:
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter a choice between 1 to 11")