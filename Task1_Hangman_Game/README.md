# Task 1: Hangman Game

## Goal
Create a simple text-based Hangman game where the player guesses a word one letter at a time.

## Simplified Scope
- ✅ Use a small list of 5 predefined words (no need to use a file or API)
- ✅ Limit incorrect guesses to 6
- ✅ Basic console input/output — no graphics or audio

## Key Concepts Used
- `random` - for selecting a random word from the list
- `while loop` - main game loop and replay functionality
- `if-else` - game logic and input validation
- `strings` - word manipulation and display
- `lists` - storing words, guessed letters, and display word

## Files
- `hangman.py` - Main game implementation

## How to Run
1. Open terminal/command prompt
2. Navigate to the Task1_Hangman_Game folder
3. Run: `python hangman.py`

## Game Features
- 5 predefined words: python, computer, programming, hangman, challenge
- Visual hangman drawing that progresses with wrong guesses
- Input validation (single letters only)
- Duplicate guess detection
- Win/lose conditions
- Replay functionality
- User-friendly console interface with emojis

## Game Rules
1. A random word is selected from the predefined list
2. Player guesses one letter at a time
3. Correct guesses reveal letters in the word
4. Wrong guesses add to the hangman drawing
5. Player wins by guessing all letters before 6 wrong guesses
6. Player loses if they make 6 wrong guesses

## Example Gameplay
```
🎮 Welcome to Hangman Game! 🎮
Word to guess: _ _ _ _ _ _
Maximum incorrect guesses allowed: 6
----------------------------------------

Word: _ _ _ _ _ _
Guessed letters: None
Incorrect guesses remaining: 6
Enter a letter: p
✅ Good guess! 'p' is in the word!

Word: p _ _ _ _ _
Guessed letters: p
Incorrect guesses remaining: 6
Enter a letter: y
✅ Good guess! 'y' is in the word!
...
```

## Learning Outcomes
This task demonstrates:
- Basic Python syntax and structure
- Random selection from collections
- String manipulation and formatting
- Loop control structures
- Conditional logic
- Input validation
- List operations
- Function organization
- User interaction design
