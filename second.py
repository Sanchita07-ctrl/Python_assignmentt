username = input("Enter username: ")
password = input("Enter password: ")

correct_username = "admin"
correct_password = "1234"

if username == correct_username and password == correct_password:
    print("Login Successful")

elif username != correct_username:
    print("Invalid Username")

elif password != correct_password:
    print("Invalid Password")

else:
    print("Login Failed")