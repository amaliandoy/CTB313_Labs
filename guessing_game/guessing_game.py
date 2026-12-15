import random

MAX_TRIES = 5
LOW = 1
HIGH = 20


def ask_for_guess(try_number):
    while True:
        text = input(f"Try {try_number}/{MAX_TRIES} - enter a number from {LOW} to {HIGH}: ")

        if not text.strip().isdigit():
            print("Numbers only, please (no letters or negatives).")
            continue

        number = int(text)
        if number < LOW or number > HIGH:
            print(f"Out of range. Pick a number between {LOW} and {HIGH}.")
            continue

        return number


def play():
    secret = random.randint(LOW, HIGH)

    for try_number in range(1, MAX_TRIES + 1):
        guess = ask_for_guess(try_number)

        if guess == secret:
            print(f"You got it! The number was {secret}. It took you {try_number} tries.")
            return

        if guess < secret:
            print("Too low!")
        else:
            print("Too high!")

    print(f"Game over. The secret number was {secret}.")


def start():
    print("--- Guess the Number ---")
    keep_playing = True

    while keep_playing:
        play()
        answer = input("Another game? (y/n): ").strip().lower()
        keep_playing = (answer == "y")

    print("Bye!")


start()
