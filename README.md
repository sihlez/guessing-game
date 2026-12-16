# Guessing Game - Python

A simple number guessing game where the player has 3 attempts to guess a secret number between 1 and 10.

## How to Play
Run: python game3.py
You have 3 attempts. After each wrong guess, it tells you how many attempts are left.

## What I Learned
- random.randint() to generate a secret number
- for loop with range(3) for attempts
- if / else and break to stop the game when you win
- f-strings to show attempts left

## Bug I Fixed
At first, "Game Over" printed even when I won. I fixed it by checking `if guess != secret:` before printing Game Over.
