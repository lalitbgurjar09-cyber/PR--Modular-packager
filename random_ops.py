import random
import string


def random_number():
    low = int(input("\nEnter minimum value: "))
    high = int(input("Enter maximum value: "))
    print("Random Number:", random.randint(low, high))


def random_list():
    count = int(input("\nHow many numbers? "))
    low = int(input("Enter minimum value: "))
    high = int(input("Enter maximum value: "))
    numbers = [random.randint(low, high) for _ in range(count)]
    print("Random List:", numbers)


def random_password():
    length = int(input("\nEnter password length: "))
    if length < 4:
        print("Password must be at least 4 characters.")
        return
    characters = string.ascii_letters + string.digits + "@#$!%&"
    password = ""
    for _ in range(length):
        password = password + random.choice(characters)
    print("Generated Password:", password)


def random_otp():
    otp = ""
    for _ in range(6):
        otp = otp + random.choice(string.digits)
    print("\nGenerated OTP:", otp)


def random_sample():
    data = input("\nEnter dataset values separated by space: ").split()
    k = int(input("How many items to pick? "))
    if k > len(data):
        print("Cannot pick more items than the dataset has.")
    else:
        print("Random Sample:", random.sample(data, k))


def dice_game():
    print("\nDice Game: You vs Computer")
    input("Press Enter to roll...")
    you = random.randint(1, 6)
    computer = random.randint(1, 6)
    print("You rolled     :", you)
    print("Computer rolled:", computer)
    if you > computer:
        print("You win!")
    elif you < computer:
        print("Computer wins!")
    else:
        print("It's a tie!")


def run_menu():
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Random Sample from Dataset")
        print("6. Dice Game Simulation")
        print("7. Back to Main Menu")
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                random_number()
            elif choice == "2":
                random_list()
            elif choice == "3":
                random_password()
            elif choice == "4":
                random_otp()
            elif choice == "5":
                random_sample()
            elif choice == "6":
                dice_game()
            elif choice == "7":
                break
            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please enter numbers only.")


if __name__ == "__main__":
    run_menu()
