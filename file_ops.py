import datetime

LOG_FILE = "toolkit_log.txt"


def create_file(name):
    with open(name, "w") as f:    
        pass
    print("File created successfully!")


def write_file(name, data):
    with open(name, "w") as f:
        f.write(data)
    print("Data written successfully!")


def read_file(name):
    with open(name, "r") as f:
        print("File Content:")
        print(f.read())


def append_file(name, data):
    with open(name, "a") as f:
        f.write("\n" + data)
    print("Data appended successfully!")


def write_log(message):
    """Save a line with date and time in the log file."""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{now}] {message}\n")


def run_menu():
    while True:
        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "5":
            break
        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice!")
            continue

        name = input("\nEnter file name: ")
        try:
            if choice == "1":
                create_file(name)
            elif choice == "2":
                write_file(name, input("Enter data to write: "))
            elif choice == "3":
                read_file(name)
            elif choice == "4":
                append_file(name, input("Enter data to append: "))
            write_log(f"File operation {choice} on {name}")
        except FileNotFoundError:
            print("File not found! Create it first.")

if __name__ == "__main__":
    run_menu()
