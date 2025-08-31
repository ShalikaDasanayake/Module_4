# The program that asks the user for a username and password which allows maximum five times.

# The correct username and password
correct_username = "python"
correct_password = "rules"

# Maximum attempts allowed
max_attempts = 5

# Attempt counter
attempts = 0

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("Welcome")
        break
    else:
        attempts += 1
        if attempts == max_attempts:
            print("Access denied")
        else:
            print("Incorrect username or password. Please try again.")