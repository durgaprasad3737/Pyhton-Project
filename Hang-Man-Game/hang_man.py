import random
word = ["apple", "banana", "mango", "orange", "grapes", "papaya"]
word = random.choice(word)
guessed = []
wrong_guesses = 0
max_attempts = 6
hangman = [
    """
     -----
     |   |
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
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

while wrong_guesses< max_attempts:
    
    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or guess.isalpha():
        print("please enter a letter")
        continue
    if guess in guessed:
        print("enter any other letter")
        continue 
    guessed.append(guess)
    if guess in word:
        print("coreect Guess!")
    else:
        wrong_guesses+= 1 
