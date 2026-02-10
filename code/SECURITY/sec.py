age = input("Enter your age: ")

if age.isdigit():
    age = int(age)   # convert string to integer

    if age >= 1 and age <= 120:
        print("Your age is:", age)
    else:
        print("Age must be between 1 and 120.")
else:
    print("Invalid input! Please enter numbers only.")
