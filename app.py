import random

def start_game():
    number_to_guess = random.randint(1, 10)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")

    while True:
        # The Bug: If the user types a letter, the program crashes here
        guess = int(input("Enter your guess: "))

        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
        else:
            print(f"You got it! The number was {number_to_guess}")
            break

if __name__ == "__main__":
    start_game()