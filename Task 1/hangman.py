
import random

# Load words from the words.txt file
def load_words():
    try:
        with open("words.txt", "r") as file:
            words = [word.strip().lower() for word in file if word.strip()]

        if not words:
            print("The words.txt file is empty.")
            return []

        return words

    except FileNotFoundError:
        print("Error: words.txt file not found!")
        return []


# Display the hangman drawing
def display_hangman(wrong_guesses):
    stages = [
        """
           _______
          |/      |
          |
          |
          |
          |
        __|__
        """,
        """
           _______
          |/      |
          |      (_)
          |
          |
          |
        __|__
        """,
        """
           _______
          |/      |
          |      (_)
          |       |
          |       |
          |
        __|__
        """,
        """
           _______
          |/      |
          |      (_)
          |      /|
          |       |
          |
        __|__
        """,
        """
           _______
          |/      |
          |      (_)
          |      /|\\
          |       |
          |
        __|__
        """,
        """
           _______
          |/      |
          |      (_)
          |      /|\\
          |       |
          |      /
        __|__
        """,
        """
           _______
          |/      |
          |      (_)
          |      /|\\
          |       |
          |      / \\
        __|__
        """
    ]

    print(stages[wrong_guesses])


# Play one round of Hangman
def play_game(words):
    secret_word = random.choice(words)

    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n" + "=" * 40)
    print("       WELCOME TO HANGMAN GAME")
    print("=" * 40)

    while wrong_guesses < max_attempts:

        display_hangman(wrong_guesses)

        # Display the hidden word
        hidden_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )

        print("\nWord:", hidden_word)
        print("Guessed letters:", sorted(guessed_letters))
        print("Remaining attempts:", max_attempts - wrong_guesses)

        guess = input("\nEnter a letter: ").lower().strip()

        # Validate the input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        # Check for duplicate guesses
        if guess in guessed_letters:
            print("You have already guessed that letter. Try another one!")
            continue

        guessed_letters.add(guess)

        # Check whether the letter is in the word
        if guess in secret_word:
            print("Good guess! The letter is correct.")

            if all(letter in guessed_letters for letter in secret_word):
                print("\nCongratulations! You guessed the word correctly!")
                print("The word was:", secret_word)
                return

        else:
            wrong_guesses += 1
            print("Wrong guess! Try again.")

    # Display the final stage after losing
    display_hangman(wrong_guesses)

    print("\nGAME OVER!")
    print("The correct word was:", secret_word)


# Ask the player whether they want another round
def play_again():
    while True:
        choice = input("\nDo you want to play again? (yes/no): ").lower().strip()

        if choice in ["yes", "y"]:
            return True

        elif choice in ["no", "n"]:
            print("\nThank you for playing Hangman!")
            print("See you again!")
            return False

        else:
            print("Invalid choice. Please enter yes or no.")


# Main function
def main():
    words = load_words()

    if not words:
        return

    print("Total words loaded:", len(words))

    while True:
        play_game(words)

        if not play_again():
            break


# Start the game
if __name__ == "__main__":
    main()
