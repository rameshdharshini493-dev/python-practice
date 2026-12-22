pin = input("Enter your 6-digit PIN code: ")

if len(pin) == 6 and pin.isdigit():
    if pin == "600078" or pin == "600092":
        print("Delivery is available!")
    else:
        print("Sorry, delivery is not available.")
else:
    print("Please enter a valid 6-digit PIN code.")
