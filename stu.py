class student:
    def __init__(self,name,grade,dob):
        self.name=name
        self.grade=grade
        self.dob=dob
    def age(self):
        a=2025-self.dob
        return a
    def display(self):
        print("Name-",self.name)
        print("Grade-",self.grade)
s1=student("Mishika",6,1887)
s1.display()
a=s1.age()
print("Age is",a)