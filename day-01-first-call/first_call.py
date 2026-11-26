"""Day 1: one model call, then a second system instruction.

An LLM call is an HTTP request. You send text. The API sends text back.
The system instruction is separate from the question. It shapes the reply
the way a widget constructor shapes a screen.
"""

import os
import sys

from google import genai

MODEL = "gemini-3.5-flash"
QUESTION = "In two sentences, what is a large language model?"


def reply(client: genai.Client, system_instruction: str) -> str:
    interaction = client.interactions.create(
        model=MODEL,
        system_instruction=system_instruction,
        input=QUESTION,
    )
    return interaction.output_text or ""


def main() -> None:
    if not os.environ.get("GEMINI_API_KEY"):
        sys.exit(
            "GEMINI_API_KEY is not set.\n"
            "Create a key at https://aistudio.google.com/apikey\n"
            "Then run: export GEMINI_API_KEY='your-key'"
        )

    client = genai.Client()
    systems = [
        "You are a patient tutor for a Flutter developer. Use plain words. No jargon pile-up.",
        "You are a pirate captain explaining ideas to a new sailor. Stay in character. Two sentences only.",
    ]

    print(f"model: {MODEL}")
    print(f"question: {QUESTION}\n")
    for index, system in enumerate(systems, start=1):
        print(f"=== reply {index} ===")
        print(f"system: {system}")
        print(reply(client, system))
        print()


if __name__ == "__main__":
    main()
