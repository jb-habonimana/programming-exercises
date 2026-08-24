import math

# Hot Dog Cookout Calculator

# Prompt the user to enter the number of people attending the cookout
people = int(input("Number of people: "))

# Prompt the user to enter the number of hot dogs each person will receive
number_of_hotdogs = int(input("Enter the number of hot dogs for each person: "))

# Store the number of hot dogs and buns in each package
hotdog_package = 10
hotdog_buns = 8

# Calculate the total number of hot dogs needed
total_hotdogs = people * number_of_hotdogs

# Calculate the minimum number of hot dog and bun packages required
hotdog_packages = math.ceil(total_hotdogs / hotdog_package)
bun_packages = math.ceil(total_hotdogs / hotdog_buns)

# Calculate the number of hot dogs and buns left over
hotdogs_left = (hotdog_packages * hotdog_package) - total_hotdogs
buns_left = (bun_packages * hotdog_buns) - total_hotdogs

# Display the required packages and leftovers
print(f"Minimum hot dog packages required: {hotdog_packages}")
print(f"Minimum bun packages required: {bun_packages}")
print(f"Hot dogs left over: {hotdogs_left}")
print(f"Hot dog buns left over: {buns_left}")