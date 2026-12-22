usernames = ["dharshini", "aarthi"]

name = input("Enter your username: ")

if len(name) < 5:
    print("Username must have at least 5 characters")
elif not name.isalnum():
    print("Use only letters and numbers")
elif name in usernames:
    print("Username already taken!")
else:
    print("Username available! Account created.")
    usernames.append(name)
