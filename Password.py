def check_password(password):
    if len(password) >= 8:
        print("Strong Password")
    else:
        print("Weak Password")

password = input("Enter your password: ")
check_password(password)
