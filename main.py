class Bird :
    def __init__(self,name,type,age):
        self.name=name
        self.type=type
        self.age=age
    def display(self):
        print("The name is ",self.name)
        print("The type is ",self.type)
        print("The age is ",self.age)

b1=Bird("tikki","parrot",4)
b2=Bird("polly","piegon",4)
b1.display()
b2.display()