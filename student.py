class Student:
    class_variable = "Wow,am shared among objects"
    def __init__(self,name,age):
        self.name=name
        self.age=age

student1=Student("Spongebob",30)
student2=Student("Patrick",35)

print(student1.name)
print(student1.age)

print(student2.name)
print(student2.age)