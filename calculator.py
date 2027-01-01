CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to safely read numbers
def read_number(prompt):
    while True:
        try:
            num = float(input(prompt))
            return num
        except ValueError:
            print("Invalid input! Please enter a number.")


# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Kilometer to Miles
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


# Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


# Kilograms to Pounds
def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Unit conversion menu
def unit_converter():
    while True:
        print("\n--- UNIT CONVERTER ---")
        print("1. Kilometer to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            print("Miles:", km_to_miles(km))

        elif choice == "2":
            c = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(c))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


# Main function
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("Thank you for using the calculator!")
            break

        elif choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":
            unit_converter()

        else:
            print("Invalid choice! Please select 1 to 6.")


# Start the program
if __name__ == "__main__":
    main()
