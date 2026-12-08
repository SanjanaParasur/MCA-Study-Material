try:
    password = input("Password: ")

    if len(password) < 8:
        raise ValueError("Password too short")

    print("Success")

except ValueError as e:
    print(e)