# Random Number Guess
import random

def guess_the_number():
    # Computer selects a random number between 1 and 100
    number = random.randint(1, 100)
    attempts = 0

    print("🎲 Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low! 📉 Try again.")
            elif guess > number:
                print("Too high! 📈 Try again.")
            else:
                print(f"🎉 Correct! The number was {number}.")
                print(f"You guessed it in {attempts} tries.")
                break

            # Hints after 1 wrong attempts
            if attempts == 1:
                if number % 2 == 0:
                    print("💡 Hint: The number is EVEN.")
                else:
                    print("💡 Hint: The number is ODD.")
            elif attempts == 5:
                if number % 5 == 0:
                    print("💡 Hint: The number is divisible by 5.")
                else:
                    print("💡 Hint: The number is NOT divisible by 5.")
        except ValueError:
            print("❌ Please enter a valid number!")

# Run the game
guess_the_number()