# This asks user for their name
name = input("What's your name? ")

# Say hello to user
print("Hello,", name)

# Named Parameters
print("Hello,", name, sep="")
print("Hello, ", end="")
print(name)

# Precursor to f strings
print("Hello, {name}")

#format 'f' string
print(f"Hello, {name}")
print(f"Hello, {name}!")

# Corner Case
# Using quotes within quotes with backslashes
print("Hello, \"friend\" ")

print("\n\n")

# Edge Case
# String methods: removing whitespace from str
name = input("Type your name again.\nAdd whitespaces only before and \nafter name!")
name = name.strip()
print(f"Hello, {name}!\n\n")

# Remove whitespace and Capitalize Name
name = input("Now type your lowercase first and last name with whitespace before and after whole name")
print(f"Hello, {name.strip().title()}!\n\n")
# OR
name = input("Do the same thing again").strip().title()
print(f"Hello, {name}!\n\n")

# Split user's name into first and last. CREATING SUBSTRINGS
name = input("Same thing again, but the program will split first and last, returning the first").strip().title()
first, last = name.split(" ")
print(f"Hello, {first}!\n\n")


##INT##

# can practice on interactie mode in calculator.py 