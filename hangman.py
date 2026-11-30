"""CodeAlpha Task 1: A simple text-based Hangman game."""

import random

WORDS = ["python", "computer", "keyboard", "program", "developer"]
MAX_WRONG_GUESSES = 6


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("\n=== HANGMAN GAME ===")
    print(f"Guess the hidden word. You have {MAX_WRONG_GUESSES} incorrect guesses.")

    while wrong_guesses < MAX_WRONG_GUESSES:
        display = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        print("\nWord:", display)
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) or "None")
        print(f"Incorrect guesses left: {MAX_WRONG_GUESSES - wrong_guesses}")

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You guessed the word:", secret_word)
            return

        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("That letter is not in the word.")

    print("\nGame over! The word was:", secret_word)


if __name__ == "__main__":
    play_game()
