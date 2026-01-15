# Importing the required built-in modules
import math
import os
import datetime
import random
import statistics

# =============================================================
# SECTION 1: math module
# =============================================================

print("=== MATH MODULE EXAMPLES ===")

# Calculate area of a circle
radius = 7
area = math.pi * math.pow(radius, 2)
print(f"The area of a circle with radius {radius} is: {area:.2f}")

# Calculate square root and factorial
number = 9
print(f"The square root of {number} is: {math.sqrt(number)}")
print(f"The factorial of {number} is: {math.factorial(number)}")

# Use trigonometric functions
angle = math.radians(45)  # Convert degrees to radians
print(f"sin(45°) = {math.sin(angle):.3f}")
print(f"cos(45°) = {math.cos(angle):.3f}")

print("\n")

# =============================================================
# SECTION 2: os module
# =============================================================

print("=== OS MODULE EXAMPLES ===")

# Get current working directory
current_directory = os.getcwd()
print(f"Current working directory: {current_directory}")

# List files in the current directory
print("Files and folders in this directory:")
for item in os.listdir(current_directory):
    print(" -", item)

print("\n")

# =============================================================
# SECTION 3: datetime module
# =============================================================

print("=== DATETIME MODULE EXAMPLES ===")

# Get current date and time
current_time = datetime.datetime.now()
print(f"Current date and time: {current_time}")

# Display formatted date
formatted_date = current_time.strftime("%A, %d %B %Y")
print(f"Formatted date: {formatted_date}")

# Calculate age from birth year
birth_year = 2000
current_year = datetime.date.today().year
age = current_year - birth_year
print(f"Someone born in {birth_year} is {age} years old in {current_year}")

print("\n")

# =============================================================
# SECTION 4: random module
# =============================================================

print("=== RANDOM MODULE EXAMPLES ===")

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)
print(f"Random number between 1 and 100: {random_number}")

# Choose a random fruit from a list
fruits = ["Apple", "Banana", "Mango", "Orange", "Peach"]
random_fruit = random.choice(fruits)
print(f"Today's random fruit is: {random_fruit}")

# Shuffle a list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(f"Shuffled numbers: {numbers}")

print("\n")

# =============================================================
# SECTION 5: statistics module
# =============================================================

print("=== STATISTICS MODULE EXAMPLES ===")

# A list of test scores
scores = [65, 70, 85, 90, 75, 80, 95, 100]

mean_score = statistics.mean(scores)
median_score = statistics.median(scores)
stdev_score = statistics.stdev(scores)

print(f"Scores: {scores}")
print(f"Mean score: {mean_score:.2f}")
print(f"Median score: {median_score}")
print(f"Standard deviation: {stdev_score:.2f}")

print("\n=== END OF ASSESSMENT ===")
