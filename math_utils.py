
def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles / 0.621371


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def kg_to_pounds(kg):
    return kg * 2.20462


def pounds_to_kg(pounds):
    return pounds / 2.20462


def run_menu():
    while True:
        print("\nUnit Conversions:")
        print("1. Kilometers to Miles")
        print("2. Miles to Kilometers")
        print("3. Celsius to Fahrenheit")
        print("4. Fahrenheit to Celsius")
        print("5. Kilograms to Pounds")
        print("6. Pounds to Kilograms")
        print("7. Back")
        choice = input("Enter your choice: ")

        if choice == "7":
            break
        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice!")
            continue

        try:
            value = float(input("Enter value: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if choice == "1":
            print("Result:", round(km_to_miles(value), 2), "miles")
        elif choice == "2":
            print("Result:", round(miles_to_km(value), 2), "km")
        elif choice == "3":
            print("Result:", round(celsius_to_fahrenheit(value), 2), "°F")
        elif choice == "4":
            print("Result:", round(fahrenheit_to_celsius(value), 2), "°C")
        elif choice == "5":
            print("Result:", round(kg_to_pounds(value), 2), "lb")
        elif choice == "6":
            print("Result:", round(pounds_to_kg(value), 2), "kg")


if __name__ == "__main__":
    run_menu()
