
import importlib

from toolkit import datetime_ops, math_ops, random_ops, uuid_ops, file_ops


def explore_module():
    print("\nExplore Module Attributes:")
    print("Examples: math, random, datetime, toolkit.file_ops")
    name = input("Enter module name to explore: ")
    try:
        module = importlib.import_module(name)
        print(f"Available Attributes in {name} module:")
        print(dir(module))
        file_ops.write_log(f"Explored module {name}")
    except ModuleNotFoundError:
        print("Module not found!")


def main():
    while True:
        print("\n" + "=" * 30)
        print("Welcome to Multi-Utility Toolkit")
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            file_ops.write_log("Opened Datetime menu")
            datetime_ops.run_menu()
        elif choice == "2":
            file_ops.write_log("Opened Math menu")
            math_ops.run_menu()
        elif choice == "3":
            file_ops.write_log("Opened Random menu")
            random_ops.run_menu()
        elif choice == "4":
            file_ops.write_log("Generated UUID")
            uuid_ops.run_menu()
        elif choice == "5":
            file_ops.write_log("Opened File menu")
            file_ops.run_menu()
        elif choice == "6":
            explore_module()
        elif choice == "7":
            print("Thank you for using the Multi-Utility Toolkit!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
