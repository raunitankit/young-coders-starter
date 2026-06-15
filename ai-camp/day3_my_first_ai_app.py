"""
Day 3 — Your First AI App
A small chatbot that ONLY answers based on a context you give it.

This is called "grounding" — it's the #1 trick to make AI more reliable.
You're going to teach an AI about a topic YOU pick, and it will refuse to
answer questions outside that topic.

Run:
    python day3_my_first_ai_app.py
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


# ─── Step 1: Give the AI a knowledge base ─────────────────────────────────
# Replace this with anything you want the AI to be an expert on:
# - your favorite video game's rules
# - facts about your pet
# - your school's policies
# - a topic from a class you're taking
#
# The AI will ONLY use this text. If asked something not in here, it should
# politely refuse — that's the grounding rule.

CONTEXT = """
Octopuses have 9 brains: one central brain and 8 small brains, one in each arm.
Each arm can taste, touch, and "think" independently.
Octopuses have 3 hearts: 2 pump blood to the gills, 1 pumps to the rest of the body.
The blood of an octopus is blue because it uses copper to carry oxygen.
Octopuses can change skin color and texture in less than a second.
The giant Pacific octopus can grow up to 16 feet wide.
"""

SYSTEM_PROMPT = f"""
You are an expert ONLY on the context below. Answer questions using ONLY this context.
If the question is not covered by the context, reply: "I don't know — that's not in
what I was taught about." Do NOT invent facts.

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


# ─── Step 2: Talk to it ──────────────────────────────────────────────────
print("🤖 OctoBot is ready. Ask questions (or 'quit' to stop).")
print()
print("Try:")
print("  - How many hearts does an octopus have?")
print("  - What color is octopus blood?")
print("  - Who won the 2026 World Cup?     (← it should refuse!)")
print()

while True:
    question = input("You: ").strip()
    if question.lower() in ("quit", "exit", ""):
        break
    answer = chat(question)
    print(f"OctoBot: {answer}")
    print()


# ─── Discussion ──────────────────────────────────────────────────────────
# 1. Did the bot ever make up an answer? (It SHOULDN'T.)
# 2. Try asking it a trick question. Did it refuse cleanly?
# 3. What's the smallest change to SYSTEM_PROMPT that makes the bot
#    refuse to talk about a topic in CONTEXT?
