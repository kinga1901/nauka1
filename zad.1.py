

class Student:
    def __init__(self, name, marks: list[int]):
        self.name = name
        self.marks = marks

    def is_passed(self) -> bool:
        average = sum(self.marks) / len(self.marks)
        return average >= 50
student1 = Student(name='Anna', marks=[60.70,80])
student2 = Student(name='Kasia', marks=[10,40,50])
print(student1.name)
print(student2.is_passed())