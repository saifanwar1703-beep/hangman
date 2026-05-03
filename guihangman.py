import tkinter as tk
import random

# Words with hints
words = {
    "python": "A programming language",
    "apple": "A fruit",
    "train": "Runs on tracks",
    "coding": "Writing programs",
    "laptop": "Portable computer"
}

word = random.choice(list(words.keys()))
hint = words[word]

guessed_word = ["_"] * len(word)
attempts = 6
used_letters = []

# Function when button is clicked


def guess_letter():
    global attempts

    guess = entry.get().lower()
    entry.delete(0, tk.END)

    if guess in used_letters:
        result_label.config(text="Already used!")
        return

    used_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        attempts -= 1

    # Update UI
    word_label.config(text=" ".join(guessed_word))
    attempts_label.config(text=f"Attempts: {attempts}")
    used_label.config(text="Used: " + " ".join(used_letters))

    if attempts <= 4:
        hint_label.config(text="Hint: " + hint)

    # Win/Lose
    if "_" not in guessed_word:
        result_label.config(text="🎉 You Won!")
    elif attempts == 0:
        result_label.config(text=f"💀 You Lost! Word: {word}")


# Window
root = tk.Tk()
root.title("Hangman Game 🎮")
root.geometry("400x500")
root.configure(bg="#222")  # dark background

# UI Elements
word_label = tk.Label(root, text=" ".join(guessed_word),
                      font=("Arial", 20), fg="white", bg="#222")
word_label.pack(pady=20)

hint_label = tk.Label(root, text="", fg="yellow", bg="#222")
hint_label.pack()

attempts_label = tk.Label(
    root, text=f"Attempts: {attempts}", fg="white", bg="#222")
attempts_label.pack()

used_label = tk.Label(root, text="Used: ", fg="white", bg="#222")
used_label.pack()

entry = tk.Entry(root)
entry.pack(pady=10)

button = tk.Button(root, text="Guess 🔤",
                   command=guess_letter, bg="blue", fg="white")
button.pack(pady=10)

result_label = tk.Label(root, text="", font=(
    "Arial", 14), fg="green", bg="#222")
result_label.pack(pady=20)

root.mainloop()
