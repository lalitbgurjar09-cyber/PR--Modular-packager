import datetime
import time


def show_current_time():
    now = datetime.datetime.now()
    print("\nCurrent Date and Time:", now.strftime("%Y-%m-%d %H:%M:%S"))
    print("Friendly format      :", now.strftime("%A, %d %B %Y, %I:%M %p"))


def date_difference():
    first = input("\nEnter the first date (YYYY-MM-DD): ")
    second = input("Enter the second date (YYYY-MM-DD): ")
    date1 = datetime.datetime.strptime(first, "%Y-%m-%d")
    date2 = datetime.datetime.strptime(second, "%Y-%m-%d")
    difference = abs((date2 - date1).days)
    print("Difference:", difference, "days")


def custom_format():
    date_text = input("\nEnter a date (YYYY-MM-DD): ")
    date = datetime.datetime.strptime(date_text, "%Y-%m-%d")
    print("Examples: %d/%m/%Y  |  %B %d, %Y  |  %A  |  %d-%b-%y")
    pattern = input("Enter your format: ")
    print("Formatted date:", date.strftime(pattern))


def stopwatch():
    input("\nPress Enter to START the stopwatch...")
    start = time.time()
    input("Press Enter to STOP the stopwatch...")
    end = time.time()
    print("Elapsed time:", round(end - start, 2), "seconds")


def countdown_timer():
    seconds = int(input("\nEnter seconds for countdown: "))
    while seconds > 0:
        print(seconds)
        time.sleep(1)
        seconds = seconds - 1
    print("Time's up!")


def run_menu():
    while True:
        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                show_current_time()
            elif choice == "2":
                date_difference()
            elif choice == "3":
                custom_format()
            elif choice == "4":
                stopwatch()
            elif choice == "5":
                countdown_timer()
            elif choice == "6":
                break
            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please check the format and try again.")
        print("=" * 30)

if __name__ == "__main__":
    run_menu()
