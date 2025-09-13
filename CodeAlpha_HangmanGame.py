import random

words = ["python", "apple", "water", "earth", "happy"]
word = random.choice(words)

hangman_stages = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

guessed_letters = []
display_word = ["_"] * len(word)
tries = 6  

print("🎮 Welcome to Hangman!\n")

while tries > 0:
    print(hangman_stages[6 - tries])
    print("Word:", " ".join(display_word))
    print(f"Wrong guesses left: {tries}")
    
    guess = input("Guess a letter: ").lower()
    
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter!")
        continue
    
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue
    
    guessed_letters.append(guess)
    
    if guess in word:
        print("✅ Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
        if "_" not in display_word:
            print("\n🎉 You Win! The word was:", word)
            break
    else:
        print("❌ Wrong guess!")
        tries -= 1

if tries == 0:
    print(hangman_stages[-1])
    print("\n💀 Game Over! The word was:", word)