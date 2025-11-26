import random

def start_game():
    number_to_guess = random.randint(1, 10)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")

    while True:
        try:
            guess_input = input("Enter your guess: ")
            guess = int(guess_input)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue  # Continue to the next iteration of the loop, prompting for input again

        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
        else:
            print(f"You got it! The number was {number_to_guess}")
            break

if __name__ == "__main__":
    start_game()