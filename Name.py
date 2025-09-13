# Ask the user for their full name in the format: First Name, Middle Name, Last Name
full_name = input("Enter your full name (First, Middle, Last): ")

# Split and trim each part
parts = [part.strip() for part in full_name.split(",")]

# Assign names, handle missing parts
first = parts[0] if len(parts) > 0 else ""
middle = parts[1] if len(parts) > 1 else ""
last = parts[2] if len(parts) > 2 else ""

# Capitalize function for each word (handles multi-word last names)
def capitalize(word):
    return " ".join(w.capitalize() for w in word.split())

first = capitalize(first)
middle = capitalize(middle)
last = capitalize(last)

# Middle initial (only if middle name exists and is not empty)
middle_initial = (middle[0].upper() + ".") if middle else ""

# Build formatted name (avoid extra space if no middle initial)
if middle_initial:
    formatted = f"{last}, {first} {middle_initial}"
else:
    formatted = f"{last}, {first}"

print(f"Formatted Name: {formatted}")