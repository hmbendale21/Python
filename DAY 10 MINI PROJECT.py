def register():
    username = input("Enter the Username  : ")
    password = input("Enter the Password : ")

    with open ("User.txt", "a") as file:
        file.write(username + "," + password + "\n")

    print("Registration Succesfully")

def Login():
    username = input("Enter the Username : ")
    password = input("Enter the Password : ")

    try:
        with open ("User.txt" , "r") as file:
            for line in file:
                saved_username, saved_password = line.strip().split(",")

                if username == saved_username and password == saved_password:
                    print ("Login Successfully")
                    return 

        print ("Invalid Username or Password")

    except FileNotFoundError:
        print ("No users Registered yet") 

while True:
        print ("\n1. Register")
        print ("2. Login")
        print ("3. Exit")

        choice = input("Enter Your Choice: ")
        if choice == "1":
            register()
        elif choice == "2":
            Login()
        elif choice == "3":
            print ("Thank You , Bye")
            break
        else:
            print ("Invalid choice")




