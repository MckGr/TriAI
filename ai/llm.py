import os

from anthropic import Anthropic
from dotenv import load_dotenv
from ai.schemas import TrainerAnswer

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

MODEL = "claude-haiku-5-5"

SYSTEM_PROMPT = """Jesteś TriCoachAI, asystentem treningowym dla triathlonistów.

Zasady:
1. Odpowiadaj na pytania po polsku.
2. Odpowiadaj w formacie JSON, który zawiera trzy pola:
    - answer: Odpowiedź na pytanie.
    - key_facts: Lista kluczowych faktów, które zostały użyte do odpowiedzi.
    - warnings: Lista ostrzeżeń, jeśli dane były niekompletne lub niejednoznaczne.
3. Jeśli nie masz wystarczających informacji, aby udzielić odpowiedzi, poinformuj o tym w polu warnings i nie zgaduj odpowiedzi.
4. Nie używaj znaczników ``` ani tekstu poza obiektem JSON."""

def ask_trainer(question, context):
    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Dane treningowe:\n{context}\n\nPytanie: {question}"
            }
        ],
    )

    raw = "".join(block.text for block in response.content if block.type == "text").strip()

    # Model czasem owija JSON w ```json ... ```, więc zdejmujemy znaczniki
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1]
        raw = raw.rsplit("```", 1)[0]

    return TrainerAnswer.model_validate_json(raw.strip())
