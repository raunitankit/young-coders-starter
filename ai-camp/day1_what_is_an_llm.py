"""
Day 1 — What is an LLM?
Your first call to an AI model.

What you'll learn today:
- What an "LLM" is (in plain words)
- How to safely store an API key
- How to talk to an LLM from Python

⚠️ Before you run this file:
1. Get an API key from your instructor (we use OpenAI in camp).
2. Save it in a file called `.env` (which is already in .gitignore — never share it).
3. Install the library: pip install openai python-dotenv

Then run:
    python day1_what_is_an_llm.py
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Read the secret key from .env into our environment.
load_dotenv()
api_key = os.environ.get("OPENAI_API_KEY")

if not api_key:
    print("⚠️ No API key found. Ask Ankit for help getting your .env set up.")
    raise SystemExit(0)

client = OpenAI(api_key=api_key)


def ask_the_ai(question: str) -> str:
    """Send a question to the AI and return its answer."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a friendly explainer who helps middle-school kids understand "
                    "computing. Always answer in 3 sentences or fewer."
                ),
            },
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content


# Try it!
print("🤖 Hi! I'm an LLM. Ask me anything (3-sentence answers only).")
print()
question = input("Your question: ")
answer = ask_the_ai(question)
print()
print(f"AI: {answer}")


# ─── What to discuss with your cohort ────────────────────────────────────
# 1. Was the answer correct? How do you KNOW?
# 2. What's a question where the AI could be wrong?
# 3. Re-run with the same question — does the answer change?
#
# Tomorrow we'll learn how to make the AI more reliable with better prompts.
