# Assignment 2 Workshopppppp PYTHON
################################### TASK 1: ####################################################################
# Addition
def add_numbers(a, b):
    return a + b

# Subtraction
def subtract_numbers(a, b):
    return a - b

# Multiplication
def multiply_numbers(a, b):
    return a * b

# Division
def divide_numbers(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b
################################### TASK 2: ####################################################################
def apply_discount(price, discount_rate):
    final_price = lambda price, discount_rate: price - (price * discount_rate / 100)
    return final_price(price, discount_rate)

# Ask user for price
price = float(input("Enter product price: "))

# Ask user for discount
discount_rate = float(input("Enter discount percentage: "))

# Calculate discounted price
result = apply_discount(price, discount_rate)

print("Final price after discount:", result)
################################# TASK 3: #######################################################################
# Input validation function
def get_number():
    while True:
        try:
            number = float(input("Enter a number: "))
            return number
        except ValueError:
            print("Invalid input! Please enter a number.")
#  Calculatorrrrrrrrrrrrrrr
while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = input("Choose an operation: ")
    if choice == "5":
        print("Goodbye!")
        break

    elif choice in ["1", "2", "3", "4"]:
        num1 = get_number()
        num2 = get_number()

        if choice == "1":
            print("Result:", add_numbers(num1, num2))
        elif choice == "2":
            print("Result:", subtract_numbers(num1, num2))
        elif choice == "3":
            print("Result:", multiply_numbers(num1, num2))
        elif choice == "4":
            print("Result:", divide_numbers(num1, num2))
    else:
        print("Invalid choice! Please choose from 1 to 5.")