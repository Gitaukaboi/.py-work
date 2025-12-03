users = {
    "john": "1234",
    "mary": "abcd"
}

username = input("Enter username: ")
password = input("Enter password: ")

saved_password = users.get(username)

if saved_password == password:
    print("Login successful!")
else:
    print("Invalid login!")