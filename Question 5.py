import random

random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# Use a loop with indexes so we can change (replace) items in the list
for i in range(len(random_numbers)):
    # If the number is greater than 50, replace it with a new random number (20 to 30)
    if random_numbers[i] > 50:
        random_numbers[i] = random.randint(20, 30)
    # Otherwise (50 or less), replace it with the string "XX"
    else:
        random_numbers[i] = "XX"

# Print the list at the end
print(random_numbers)