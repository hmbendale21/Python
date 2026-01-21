A= int(input("Enter first number:"))
B= int(input ("Enter second number: "))
C = int (input ("Enter third Number : "))
D = int (input("Enter fourth number : "))

if A > B and A > C and A > D:
    print (f" {A} is greater than {B} , {C} and {D}")
    
elif B > A and B > C and B > D :
    print (f" {B} is greater than {A} and {C} and {D}") 
    
elif  C > A and C > B and C > D :
    print (f" {C} is greater than {A} and {B} and {D} ")
    
elif D > A and D > B and D > C :
    print (f" {D} is greater than {A} and {B} and {C} ")

else :
    print ("All numbers are equal... ")    