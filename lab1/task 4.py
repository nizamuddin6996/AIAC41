class Student:
    def __init__(self, name="", roll_no=0, marks=0.0):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def add_details(self):
        self.name = input("Enter student name: ")
        self.roll_no = int(input("Enter roll number: "))
        self.marks = float(input("Enter marks: "))

    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Marks: {self.marks}")

# Example usage
student1 = Student()
student1.add_details()
student1.display()