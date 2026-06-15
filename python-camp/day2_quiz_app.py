"""
Day 2 — Quiz App
A multiple-choice quiz with scoring.

What you'll learn today:
- Functions (chunks of code with a name)
- Dictionaries (key/value pairs)
- Loops over a list of questions
"""

# Each question is a dictionary with the text, choices, and which one is right.
QUESTIONS = [
    {
        "text": "What does 'print' do in Python?",
        "choices": ["a) Sends to a printer", "b) Shows text on screen", "c) Deletes a file"],
        "answer": "b",
    },
    {
        "text": "Which symbol starts a comment?",
        "choices": ["a) //", "b) /*", "c) #"],
        "answer": "c",
    },
    # TODO: add 3 more questions of your own (about anything — sports, animals, music).
]


def ask_question(q: dict) -> bool:
    """Show one question. Return True if the player got it right."""
    print()
    print(q["text"])
    for choice in q["choices"]:
        print(f"  {choice}")
    answer = input("Your answer (a/b/c): ").strip().lower()
    return answer == q["answer"]


def main():
    print("🧠 Quiz time!")
    score = 0
    for q in QUESTIONS:
        if ask_question(q):
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ The right answer was: {q['answer']}")

    print()
    print(f"🏆 Final score: {score} / {len(QUESTIONS)}")


# This is the standard Python pattern to run main() when the file is executed.
if __name__ == "__main__":
    main()


# ─── Stretch goals ──────────────────────────────────────────────────────
# 1. Add a time limit (use the time module).
# 2. Shuffle the questions each game (use random.shuffle).
# 3. Save the high score to a file (we'll learn this on Day 3).
