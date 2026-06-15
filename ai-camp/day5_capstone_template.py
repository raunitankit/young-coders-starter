"""
Day 5 — Capstone Demo
Build YOUR OWN AI app this morning. Demo it this afternoon.

This file is your starter scaffold. Pick ONE of the project ideas below
(or invent your own), and use the Day 3 grounding pattern.

✏️ Ideas your past cohort built:
- A homework helper that ONLY answers questions about Mexican history
  (because the kid had a Mexican history test that week)
- A pet-care advisor that ONLY knows about caring for dogs
- A "what should I cook?" bot grounded on the family's pantry list
- A space-fact buddy that ONLY uses NASA's public facts
- A book-buddy that ONLY answers questions about ONE book they're reading
- A bot that ONLY plays a single text adventure game with rules YOU wrote

The rule: your AI must REFUSE to answer questions outside its topic.
That's what "grounded" means. That's what makes your AI better than ChatGPT
for this specific task.
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


# ─── Step 1: What is YOUR app about? ──────────────────────────────────────
APP_NAME = "____________________"      # ← write the name of your app
APP_DESCRIPTION = "____________________"  # ← one sentence: what does it do?


# ─── Step 2: Give it knowledge ────────────────────────────────────────────
# Put EVERYTHING your AI is allowed to talk about in here.
# This can be facts you wrote, copy-pasted from a website, or made up rules
# for a game.
CONTEXT = """
(replace this with your real context — facts, rules, instructions, etc.)
"""


# ─── Step 3: Write a strict system prompt ─────────────────────────────────
SYSTEM_PROMPT = f"""
You are the AI behind {APP_NAME}. {APP_DESCRIPTION}

You ONLY know what's in the CONTEXT below. If asked something outside this,
politely say so. DO NOT make up facts.

CONTEXT:
{CONTEXT}
"""


def chat(user_message: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
    )
    return response.choices[0].message.content


def main():
    print(f"🚀 Welcome to {APP_NAME}.")
    print(f"   {APP_DESCRIPTION}")
    print()
    while True:
        question = input("You: ").strip()
        if question.lower() in ("quit", "exit", ""):
            print("Bye!")
            break
        print(f"AI: {chat(question)}")
        print()


if __name__ == "__main__":
    main()


# ─── Demo notes (what to say when you show parents) ─────────────────────
# 1. What does your app do?
# 2. Show a question it answers WELL.
# 3. Show a question it correctly REFUSES.
# 4. What would you add next if you had more time?
#
# Push this file to your camp GitHub repo BEFORE the showcase so we can
# all see what everyone built.
