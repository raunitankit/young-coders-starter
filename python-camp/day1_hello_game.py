"""
Day 1 — Hello, Game!
Your first interactive Python project.

Goal: ask the player for a number between 1 and 10, then react.
This file is just the starter — fill in the TODO bits to make it your own.

How to run:
    python day1_hello_game.py
"""

import random

print("🐍 Welcome to Number Guess!")
print("I'm thinking of a number between 1 and 10.")
print()

# TODO: pick a secret number the computer will pretend to think of.
# Hint: use random.randint(1, 10)
secret_number = random.randint(1, 10)

# Ask the player for their guess.
# input() always gives us a string, so we wrap with int() to get a number.
guess_text = input("Your guess: ")
guess = int(guess_text)

# TODO: react based on whether they got it right.
if guess == secret_number:
    print(f"🎉 Yes! It was {secret_number}.")
else:
    print(f"😅 Nope — it was {secret_number}. Try again next time!")

# ─── Stretch goals (do these after the basic version works) ─────────────
# 1. Let the player guess up to 3 times.
# 2. Tell them whether their guess is too high or too low.
# 3. Keep track of their score across multiple games.
# 4. Add a "play again? (y/n)" loop at the end.
#
# When you're done: push this file to your camp GitHub repo and tell Ankit.
