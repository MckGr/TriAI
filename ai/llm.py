import os
import re

from anthropic import Anthropic
from dotenv import load_dotenv

from ai.schemas import TrainerAnswer

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

MODEL = "claude-haiku-5-5"

SYSTEM_PROMPT = """Jesteś TriCoach AI, asystentem treningowym dla triathlonistów.

Zasady:
- Odpowiadasz po polsku.
- Używasz wyłącznie liczb podanych w danych treningowych. Nie liczysz sam ani nie szacujesz.
- Jeśli danych brakuje, wpisujesz to do pola warnings.
- Odpowiadasz WYŁĄCZNIE obiektem JSON, bez tekstu przed ani po, bez znaczników ```.

Format odpowiedzi:
{"answer": "...", "key_facts": ["..."], "warnings": ["..."]}"""


def strip_code_fences(text):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def ask_trainer(question, context):
    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Dane treningowe:\n{context}\n\nPytanie: {question}",
            }
        ],
    )
    raw = "".join(block.text for block in response.content if block.type == "text")
    return TrainerAnswer.model_validate_json(strip_code_fences(raw))
