
import random

guess = 6
words = ["basic", "python", "coding", "robot", "engine"]

word = random.choice(words)
i = 0
guessed_letters = []

print("Welcome User")
print("How to play:")
print("Guess the letters in the hidden word.")
print("You have a maximum of 6 wrong guesses.")
print("")

while i < guess:
    print("\nGuess a letter")
    letter = input("> ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("Please enter just one letter.")
        continue

    if letter in guessed_letters:
        print("You have already guessed that letter.")
        continue

    guessed_letters.append(letter)

    if letter in word:
        position = word.index(letter) + 1

        if position == 1:
            print(f"You guessed the {position}st letter.")
        elif position == 2:
            print(f"You guessed the {position}nd letter.")
        elif position == 3:
            print(f"You guessed the {position}rd letter.")
        else:
            print(f"You guessed the {position}th letter.")

        print("Correct guess!")

    else:
        print("Wrong guess, try again.")
        i += 1
        print(f"You have {guess - i} guesses left.")

    display = ""
    for character in word:
        if character in guessed_letters:
            display += character + " "
        else:
            display += "_ "

    print("Word:", display)

    if all(character in guessed_letters for character in word):
        print("Congratulations! You guessed the word!")
        break

else:
    print(f"Game over! The word was {word}.")
  
