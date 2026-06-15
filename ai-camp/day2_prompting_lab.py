"""
Day 2 — Prompting Lab
Why what you SAY to an AI matters more than the AI itself.

What you'll learn today:
- Three prompting strategies (zero-shot, few-shot, role-play)
- How to compare AI outputs side-by-side
- Why small changes to your prompt change the answer a LOT

Run:
    python day2_prompting_lab.py
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


def ask(prompt: str, system: str = "You are a helpful assistant.") -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content


# ─── Compare three prompting strategies on the same question ──────────────
QUESTION = "What's a fun fact about octopuses?"

print("─" * 60)
print("STRATEGY 1: Just ask (zero-shot)")
print("─" * 60)
print(ask(QUESTION))

print()
print("─" * 60)
print("STRATEGY 2: Give it examples (few-shot)")
print("─" * 60)
print(
    ask(
        QUESTION,
        system=(
            "You are a fun fact bot. Examples:\n"
            "Q: Fun fact about cats? A: Cats can rotate their ears 180 degrees.\n"
            "Q: Fun fact about bees? A: Bees recognize human faces.\n"
            "Reply in ONE short sentence."
        ),
    )
)

print()
print("─" * 60)
print("STRATEGY 3: Give it a role (role-play)")
print("─" * 60)
print(
    ask(
        QUESTION,
        system=(
            "You are an enthusiastic marine biologist who has spent 20 years studying "
            "cephalopods. Share one mind-blowing fact in a sentence."
        ),
    )
)

print()
print("✏️  Now your turn — change QUESTION at the top of the file and re-run.")
print("    Try: 'How does a microwave work?' or 'What is a black hole?'")
print()
print("Discussion:")
print("- Which strategy gave the BEST answer? Why?")
print("- Which gave the SHORTEST? The most ACCURATE?")
print("- Could you tell if any of them was made up?")
