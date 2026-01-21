# try:
#     age = int(input("Enter your age : "))
#     print ("Age is " , age)
# except :
#     print ("enter valid age in number ")



# try:
#     a = int(input("Enter a number : "))
#     b = int(input("Enter a number : "))
#     print (a/b)
# except ZeroDivisionError:
#     print ("Cannot divide by Zero")



# try:
#     with  open ("User.txt" , "r") as file:
#         print (file.read())
# except FileNotFoundError:
#     print ("File not found ")


# try:
#     num = int(input("Enter a Number :"))
#     print (10/num)
# except ValueError:
#     print ("Enter only Number")

# except ZeroDivisionError:
#     print ("Number cannot be zero")


# try:
#     file= open ("User.txt" , "r")
#     print (file.read())
# except FileNotFoundError:
#     print ("Error Occured")
# finally:
#     file.close()
#     print ("File closed")

User = {
    "Himanshu" : "Him"
}
try:
    Username = input("Enter your Username :")
    Password = input("Enter your Password :")
    if User[Username] == Password:
        print ("Login Successful")
    else:
        print ("Wrong Password")
except KeyError:
    print("Username not Found")


