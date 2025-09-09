import random

def hangman_game():
    """
    Simple Hangman Game
    Player guesses a word one letter at a time with 6 maximum incorrect guesses.
    """
    
    # List of 5 predefined words
    words = ["python", "computer", "programming", "hangman", "challenge"]
    
    # Randomly select a word
    word_to_guess = random.choice(words).lower()
    
    # Initialize game variables
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6
    
    # Create display word with underscores
    display_word = ["_" for _ in word_to_guess]
    
    print("🎮 Welcome to Hangman Game! 🎮")
    print(f"Word to guess: {' '.join(display_word)}")
    print(f"Maximum incorrect guesses allowed: {max_incorrect}")
    print("-" * 40)
    
    # Main game loop
    while incorrect_guesses < max_incorrect and "_" in display_word:
        print(f"\nWord: {' '.join(display_word)}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Incorrect guesses remaining: {max_incorrect - incorrect_guesses}")
        
        # Get player's guess
        guess = input("Enter a letter: ").lower().strip()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter only!")
            continue
        
        if guess in guessed_letters:
            print("❌ You already guessed that letter!")
            continue
        
        # Add guess to guessed letters
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in word_to_guess:
            print(f"✅ Good guess! '{guess}' is in the word!")
            
            # Update display word
            for i, letter in enumerate(word_to_guess):
                if letter == guess:
                    display_word[i] = guess
        else:
            incorrect_guesses += 1
            print(f"❌ Sorry, '{guess}' is not in the word.")
            print_hangman(incorrect_guesses)
    
    # Game over - check win/lose condition
    if "_" not in display_word:
        print(f"\n🎉 Congratulations! You guessed the word: '{word_to_guess}'")
        print(f"You won with {incorrect_guesses} incorrect guesses!")
    else:
        print(f"\n💀 Game Over! You've run out of guesses.")
        print(f"The word was: '{word_to_guess}'")
        print_hangman(incorrect_guesses)

def print_hangman(incorrect_count):
    """
    Print hangman drawing based on number of incorrect guesses
    """
    stages = [
        "",  # 0 incorrect
        "   +---+\n       |\n       |\n       |\n      ===",  # 1 incorrect
        "   +---+\n   |   |\n       |\n       |\n      ===",  # 2 incorrect  
        "   +---+\n   |   |\n   O   |\n       |\n      ===",  # 3 incorrect
        "   +---+\n   |   |\n   O   |\n   |   |\n      ===",  # 4 incorrect
        "   +---+\n   |   |\n   O   |\n  /|   |\n      ===",  # 5 incorrect
        "   +---+\n   |   |\n   O   |\n  /|\\  |\n      ===",  # 6 incorrect - game over
    ]
    
    if 0 <= incorrect_count <= 6:
        print(stages[incorrect_count])

def main():
    """
    Main function to run the game with replay option
    """
    print("=" * 50)
    print("       HANGMAN GAME - TASK 1")
    print("=" * 50)
    
    while True:
        hangman_game()
        
        # Ask if player wants to play again
        play_again = input("\nWould you like to play again? (y/n): ").lower().strip()
        if play_again != 'y' and play_again != 'yes':
            print("Thanks for playing! Goodbye! 👋")
            break
        print("\n" + "=" * 50)

if __name__ == "__main__":
    main()
