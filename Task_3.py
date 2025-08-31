# Define variables as smallest and largest numbers
smallest = None
largest = None

while True:
    user_input = input("Enter a number (or just press Enter to quit): ")
    if user_input == "":

# Exit the loop if the input is empty
        break
    try:
        number = float(user_input)  # Convert input to a number (supports integers and decimals)

 # Update smallest and largest values
        if smallest is None or number < smallest:
            smallest = number
        if largest is None or number > largest:
            largest = number
    except ValueError:
        print("Please enter a valid number.")

# Display the result after the loop
if smallest is None:
    print("No numbers were entered.")
else:
    print("Smallest number entered:", smallest)
    print("Largest number entered:", largest)
