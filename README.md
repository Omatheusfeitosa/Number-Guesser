# Number Guessing Game 🎯

This is a simple number guessing game written in Python. The program asks the user to input an upper limit for the random number, then prompts the user to guess the number. It gives feedback if the guess is too high or too low, and tracks the number of attempts.

## How It Works

1. The user is prompted to enter a number — this will be the upper bound.
2. The program generates a random number between 0 and the chosen upper bound.
3. The user tries to guess the number.
4. The game gives feedback on whether the guess is too high or too low.
5. When the correct number is guessed, the program congratulates the user and displays the number of attempts.

## Example

```bash
Type a number: 20  
Guess the number: 10  
You're under the number!  
Guess the number: 15  
You're above the number!  
Guess the number: 12  
Congratulations you got the number!  
You got it in 3 guesses!
