users = {
    "admin": "1234",
    "apurva": "pass123",
    "student": "12345"
}

try:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username not in users:
        raise KeyError("Username not found")

    if users[username] != password:
        raise ValueError("Incorrect password")

    print("Login Successful!")

except KeyError as e:
    print("Error:", e)

except ValueError as e:
    print("Error:", e)

finally:
    print("Login process completed")