import random

def hangman():
    words = ['python', 'programming', 'hangman', 'challenge', 'codealpha', 'internship']
    word = random.choice(words)
    guessed_letters = set()
    correct_letters = set(word)
    attempts = 6
    guessed_word = ['_' for _ in word]

    print("Welcome to Hangman!")
    print("Guess the word:", ' '.join(guessed_word))

    while attempts > 0 and set(guessed_word) != correct_letters:
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single alphabetic character.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.")
            continue

        guessed_letters.add(guess)

        if guess in correct_letters:
            for idx, letter in enumerate(word):
                if letter == guess:
                    guessed_word[idx] = guess
            print("Good guess!")
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

        print(' '.join(guessed_word))

    if set(guessed_word) == correct_letters:
        print(f"Congratulations! You guessed the word: {word}")
    else:
        print(f"Game over! The word was: {word}")

if __name__ == "__main__":
    hangman()
