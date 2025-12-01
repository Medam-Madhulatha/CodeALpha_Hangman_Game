import random

# 1. Predefined list of 5 words
words = ["python", "apple", "chair", "laptop", "orange"]

# 2. Choose a random word
secret_word = random.choice(words)

# 3. Create a list to hold guessed letters
guessed = ["_"] * len(secret_word)

# 4. Maximum wrong guesses
max_attempts = 6
wrong_attempts = 0

print("=== WELCOME TO HANGMAN ===")

# 5. Game loop
while wrong_attempts < max_attempts and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print(f"Wrong attempts left: {max_attempts - wrong_attempts}")

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter!")
        continue

    if guess in secret_word:
        print("Good guess!")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed[i] = guess
    else:
        print("Wrong guess!")
        wrong_attempts += 1

# 6. Game result
if "_" not in guessed:
    print("\n🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("\n❌ Out of attempts! The word was:", secret_word)