# Rock, Paper, Scissors Game 🎮

A simple Rock, Paper, Scissors game built in Python. You can play against the computer in a command-line interface. The game continues until you type `"Quit"`.

---

## Features

- Play against a computer with random choices.
- Input validation (only accepts `"Rock"`, `"Paper"`, `"Scissor"`, or `"Quit"`).
- Displays the computer's choice and the game outcome for each round.
- Continuous play until the user chooses to quit.

---

## How to Run

1. Clone or download the repository.  
2. Open the project folder in **VS Code**.  
3. Open the terminal in VS Code (`Ctrl + `) and run:
    python rock_paper_scissors.py
4. Follow the on-screen instructions:
    Choose Rock/Paper/Scissor: Rock
    Computer chose Paper. You lose, computer wins!
5. To exit the game, type:
    Quit

## Sample Gameplay

    Choose Rock/Paper/Scissor: Rock
    Computer chose Scissor. You win, computer loses!

    Choose Rock/Paper/Scissor: Paper
    Computer chose Paper. Tie

    Choose Rock/Paper/Scissor: Quit
    Exiting game! Goodbye

## Code Overview

1. random.choice() is used to select the computer's move.
2. A while True loop keeps the game running until the user types "Quit".
3. Conditional statements (if/elif/else) determine the winner of each round.

## Improvements in This Version

1. Cleaner and formatted output for better readability.
2. Clear separation of win, lose, and tie outcomes.
3. Improved input validation to handle invalid or lowercase entries.