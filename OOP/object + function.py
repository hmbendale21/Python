class student():
    def __init__(self , name , age ):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello , my name is " , self.name)
    def show(self):
        print(" i am " , self.age , "years old")

s1=student("Himanshu" , 21)
s1.greet()  
s1.show()

