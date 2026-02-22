import random


def choose_difficulty():
    print("\nSelect Difficulty Level:")
    print("1. Easy (10 attempts)")
    print("2. Medium (7 attempts)")
    print("3. Hard (5 attempts)")

    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice == '1':
            return 10
        elif choice == '2':
            return 7
        elif choice == '3':
            return 5
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


def get_valid_guess():
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            if 1 <= guess <= 100:
                return guess
            else:
                print("Please enter a number between 1 and 100.")
        except ValueError:
            print("Invalid input! Please enter a number.")


def play_game():
    secret_number = random.randint(1, 100)
    attempts = choose_difficulty()
    score = 0

    print("\nGame Started! Guess the number between 1 and 100.")

    while attempts > 0:
        print(f"\nAttempts left: {attempts}")
        guess = get_valid_guess()

        if guess == secret_number:
            score = attempts * 10
            print(f"\n🎉 Congratulations! You guessed it correctly!")
            print(f"Your Score: {score}")
            return
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        attempts -= 1

    print("\n❌ Game Over! You ran out of attempts.")
    print(f"The correct number was: {secret_number}")


def main():
    print("===== NUMBER GUESSING GAME =====")

    while True:
        play_game()
        again = input("\nDo you want to play again? (yes/no): ").lower()
        if again != 'yes':
            print("Thanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    main()