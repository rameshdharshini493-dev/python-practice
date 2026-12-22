user_name = "dharshini"
correct_pin = "7012"
attempts = 0

while attempts < 3:
    pin = input("Enter your ATM PIN: ")

    if pin == correct_pin:
        print("Login Successful!")
        print("Welcome to ATM")
        break
    else:
        attempts += 1
        print("Incorrect PIN!")
        print("Attempts left:", 3 - attempts)

    if attempts == 3:
        print("Your ATM account is locked!")
