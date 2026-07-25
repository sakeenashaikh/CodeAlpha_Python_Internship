import random

# List of words
words = ["python", "apple", "laptop", "ocean", "school"]

# Select a random word
word = random.choice(words)

guessed_letters = []
tries = 6

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")

while tries > 0:
    display_word = ""

    # Show guessed letters
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if word is completed
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        tries -= 1
        print("❌ Wrong guess!")
        print("Remaining tries:", tries)

# If player loses
if tries == 0:
    print("\n😢 Game Over!")
    print("The correct word was:", word)