# Implement an algorithm for calculating an approximation for the value of pi (π).

import random

# Asks the user how many random points to generate
N = int(input("Enter the number of random points to generate: "))

n = 0       # counter for points inside the circle
count = 0   # total points generated do far

while count < N:

# Generate random point (x,y) inside the square {-1, 1} x {-1, 1}
    x = random.uniform(-1,1)
    y = random.uniform(-1,1)

# Check if the point is inside the unit circle
    if x**2 + y**2 <= 1:
        n += 1

    count += 1
# Calculate approximation for the value of pi
pi_approx = 4 * n / N

print("Approximate value of pi:", pi_approx)

