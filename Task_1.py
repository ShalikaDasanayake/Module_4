# The program to print out all numbers divisible by three in the range of 1-1000.

# Step 01
number = 1

# All numbers upto 1000
while number <= 1000:

# Then check if the number is divisible by 3
    if number % 3 == 0:
        print(number)

# Try next number
    number += 1