# person = {
#     "name": "himanshu",
#     "age": 22,
#     "gender": "male "
# }

# print (person ["name"])

# person ["age"] = 21
# print (person ["age"])

# person ["Course"] = "Ai"
# print (person ["Course"])

# for key in person:
#     print (key)

# for value in person.values():
#     print(value)

# for key , value in person.items():
#     print (key, ":" ,value)


# print (person.get("name"))

# print (person.pop("age"))
# print (person)

# student = {
#     "name" : "Himanshu",
#     "marks" : 99,
#     "Subject" : "Python",
#     "passed" : True
#     }
# if student ["marks"] >= 40:
#     print ("Pass")
    
# else:
#     print ("Failed")


# Store marks of 3 subjects in a dictionary
# Calculate total using loop

# Marks = {
#     "AI" : 98,
#     "dbms" : 88,
#     "CN" : 95
# }

# total = 0
# for subject in Marks:
#     total = total + Marks[subject]

# print ("total Marks :" ,total)

users = {
    "name": "Himanshu21"
    }

Username = input("Enter the Username : ")
password = input ("Enter the password : ")

if Username in users:
    if users[Username] == password:
        print ("Login Successful")
    else:
        print ("Incorrect Password")
else:
    print ("Username not found")

