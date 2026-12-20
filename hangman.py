
import random

words = ["apple", "python", "computer", "school", "flower"]

print("Welcome to Hangman Game!")

while True:

    secret_word = random.choice(words)
    guessed_letters = []
    attempts = 0
    max_attempts = 6

    while attempts < max_attempts:

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "_"

        print("\nWord:", " ".join(display_word))
        print("Incorrect guesses:", attempts, "/", max_attempts)

        if "_" not in display_word:
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts += 1

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("\nFinal Word:", " ".join(display_word))

    if "_" not in display_word:
        print("Congratulations! You won!")
    else:
        print("Game Over! You lost!")
        print("The correct word was:", secret_word)

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thank you for playing!")
        break
