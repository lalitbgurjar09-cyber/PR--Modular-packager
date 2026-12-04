import math
from toolkit import math_utils


def factorial():
    number = int(input("\nEnter a number: "))
    if number < 0:
        print("Factorial is not defined for negative numbers.")
    else:
        print("Factorial:", math.factorial(number))


def compound_interest():
    principal = float(input("\nEnter principal amount: "))
    rate = float(input("Enter rate of interest (in %): "))
    time = float(input("Enter time (in years): "))
    amount = principal * (1 + rate / 100) ** time
    print(f"Compound Interest (Total Amount): {amount:.2f}")
    print(f"Interest earned only            : {amount - principal:.2f}")


def trigonometry():
    angle = float(input("\nEnter angle in degrees: "))
    radians = math.radians(angle)
    print("sin:", round(math.sin(radians), 4))
    print("cos:", round(math.cos(radians), 4))
    print("tan:", round(math.tan(radians), 4))


def logarithm():
    number = float(input("\nEnter a positive number: "))
    if number <= 0:
        print("Number must be greater than 0.")
    else:
        print("Natural log (ln)  :", round(math.log(number), 4))
        print("Log base 10       :", round(math.log10(number), 4))


def area_of_shapes():
    print("\n1. Circle  2. Rectangle  3. Triangle  4. Square")
    shape = input("Choose a shape: ")
    if shape == "1":
        r = float(input("Enter radius: "))
        print("Area of Circle:", round(math.pi * r * r, 2))
    elif shape == "2":
        l = float(input("Enter length: "))
        w = float(input("Enter width: "))
        print("Area of Rectangle:", l * w)
    elif shape == "3":
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        print("Area of Triangle:", 0.5 * b * h)
    elif shape == "4":
        s = float(input("Enter side: "))
        print("Area of Square:", s * s)
    else:
        print("Invalid shape!")


def run_menu():
    while True:
        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Logarithm")
        print("6. Unit Conversions (Custom Module)")
        print("7. Back to Main Menu")
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                factorial()
            elif choice == "2":
                compound_interest()
            elif choice == "3":
                trigonometry()
            elif choice == "4":
                area_of_shapes()
            elif choice == "5":
                logarithm()
            elif choice == "6":
                math_utils.run_menu()
            elif choice == "7":
                break
            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please enter numbers only.")

if __name__ == "__main__":
    run_menu()
