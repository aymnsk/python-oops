class Student:
    def __init__(self, roll_no, name, marks):
        self.__roll_no = roll_no
        self.__name = name
        self.__marks = marks

    def get_roll_no(self):
        return self.__roll_no

    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks

    def set_marks(self, new_marks):
        self.__marks = new_marks

    def display_info(self):
        print(f"Roll No: {self.__roll_no}, Name: {self.__name}, Marks: {self.__marks}")


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self):
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))
        new_student = Student(roll_no, name, marks)
        self.students.append(new_student)
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students found!")
        else:
            print("\n--- Student List ---")
            for student in self.students:
                student.display_info()

    def update_marks(self):
        roll_no = input("Enter Roll No to update marks: ")
        found = False
        for student in self.students:
            if student.get_roll_no() == roll_no:
                new_marks = float(input("Enter new marks: "))
                student.set_marks(new_marks)
                print("Marks updated successfully!")
                found = True
                break
        if not found:
            print("Student not found!")

    def menu(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Update Marks")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.view_students()
            elif choice == '3':
                self.update_marks()
            elif choice == '4':
                print("Exiting system...")
                break
            else:
                print("Invalid choice, try again!")


if __name__ == "__main__":
    system = StudentManagement()
    system.menu()
