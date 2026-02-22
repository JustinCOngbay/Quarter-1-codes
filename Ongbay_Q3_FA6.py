student = {}

student["name"] = input("Please enter your name:")

while True:
    try:
        age = int(input("Please enter your age: "))
        if age <= 0:
            print("Invalid age. Age cannot be negative nor zero. Please enter a valid age.")
        else:
            student["age"] = age
            break
    except ValueError:
        print("Invalid input. Please enter a whole number.")

student["subject"] = input("Please enter your favorite subject:")

print("\nStudent record:")
print("Name:", student["name"])
print("Age:", student["age"])
print("Favorite Subject:", student["subject"])