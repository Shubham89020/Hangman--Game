import random

def hangman():
    words = ["apple", "tiger", "python", "mango", "chair"]

    word = random.choice(words)
    guessed = []
    attempts = 6

    print("Welcome to Hangman Game!")

    while attempts > 0:
        display = ""

        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Attempts left:", attempts)

        if all(letter in guessed for letter in word):
            print("Congratulations! You won!")
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed:
            print("You already guessed this letter.")
            continue

        guessed.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            attempts -= 1
            print("Wrong guess!")

    else:
        print("\nGame Over!")
        print("The word was:", word)

hangman()
