import random

# Words with hints
words = {
    "python": "A programming language",
    "apple": "A fruit",
    "train": "Runs on tracks",
    "coding": "Writing programs",
    "laptop": "Portable computer"
}

# Pick random word and hint
word = random.choice(list(words.keys()))
hint = words[word]

# Create blanks
guessed_word = ["_"] * len(word)
attempts = 6
used_letters = []

# Game loop
while attempts > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Attempts left:", attempts)
    print("Used letters:", " ".join(used_letters))

    # Show hint after 2 wrong attempts (optional logic)
    if attempts <= 4:
        print("Hint:", hint)

    guess = input("Enter a letter: ").lower()

    # Prevent repeating guesses
    if guess in used_letters:
        print("You already guessed that letter!")
        continue

    used_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        attempts -= 1
        print("Wrong guess!")

# Final result
if "_" not in guessed_word:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n💀 You lost! The word was:", word)
