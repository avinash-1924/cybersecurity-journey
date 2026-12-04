username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("Login Successful!")
    print("Welcome to Cybersecurity Lab")

else:
    print("Access Denied!")
    print("Invalid username or password")