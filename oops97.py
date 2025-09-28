class Student:
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
        print("adding new student details")
s1=Student('karan', 68)
print(2)
#s2=Student("bob",89)

print(f"name: {s1.name}, marks: {s1.marks}")