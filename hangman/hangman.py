import random

# list of words
words = ["python", "hangman", "coding", "program", "developer"]

# choosing a random word
word = random.choice(words)

guessed_letters = []
attempts = 6

print("Welcome to Hangman Game")

while attempts > 0:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word = display_word + letter + " "
        else:
            display_word = display_word + "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("You guessed the word correctly!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed this letter")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        attempts = attempts - 1
        print("Wrong guess")
        print("Attempts left:", attempts)

if attempts == 0:
    print("Game Over")
    print("The word was:", word)
