import random

words = ["python", "computer", "programming", "college", "student"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

print("Welcome to the Hangman Game!")

while incorrect_guesses < max_guesses:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word correctly!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess! ✅")
    else:
        incorrect_guesses += 1
        remaining = max_guesses - incorrect_guesses
        print("Wrong guess! ❌")
        print("Guesses remaining:", remaining)

if incorrect_guesses == max_guesses:
    print("\nGame Over!")
    print("The correct word was:", word)