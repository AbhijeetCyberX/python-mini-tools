try:
    password = input("Enter password: ")

    if len(password) < 8:
        raise ValueError("Password must have 8 characters.")

    if not any(c.isupper() for c in password):
        raise ValueError("Add an uppercase letter.")

    if not any(c.isdigit() for c in password):
        raise ValueError("Add a number.")

    if not any(not c.isalnum() for c in password):
        raise ValueError("Add a special character.")

    print("[+] Password meets basic requirements.")

except ValueError as error:
    print("[ERROR]", error)

finally:
    print("[*] Password audit completed.")