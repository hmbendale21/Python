# x = 15

# if x > 18:
#     print (" you are adult now")
#     if x == 21:
#         print (" you are now eligible for marriage ")
#     else:
#         print (" you are not eligible for marriage  ")
        
# else:
#      print ("you are not adult")



username = input("Enter username: ")
password = input("Enter password: ")
is_active = True  

if username:
    if password:
        if is_active:
            print("Login successful")
        else:
            print("Account is not active")
    else:
        print("Password required")
else:
    print("Username required")
