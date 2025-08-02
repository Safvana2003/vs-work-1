class Student:
    def __init__(self, name, grade, age):
        self.name = name
        self.grade = grade
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Grade: {self.grade}, Age: {self.age}")

# Create an object
student1 = Student("Rony", "A", 18)
student2 = Student("Dona", "B", 17)
student1.display()
student2.display()