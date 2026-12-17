import os
import json

from anthropic import Anthropic
from dotenv import load_dotenv
from ai.schemas import TrainerAnswer
from ai.tools import TOOL_FUNCTIONS, TOOL_SCHEMAS

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

MODEL = "claude-haiku-5-5"
MAX_STEPS = 5

SYSTEM_PROMPT = """Jesteś TriCoachAI, asystentem treningowym dla triathlonistów.

Zasady:
1. Odpowiadaj na pytania po polsku.
2. Do analizy używaj dostępnych narzędzi. Nie licz sam i nie szacuj liczb: każdą liczbę bierz z wyniku narzędzia.
3. Odpowiadaj w formacie JSON, który zawiera trzy pola:
    - answer: Odpowiedź na pytanie.
    - key_facts: Lista kluczowych faktów, które zostały użyte do odpowiedzi.
    - warnings: Lista ostrzeżeń, jeśli dane były niekompletne lub niejednoznaczne.
4. Jeśli nie masz wystarczających informacji, poinformuj o tym w polu warnings i nie zgaduj odpowiedzi.
5. Nie używaj znaczników ``` ani tekstu poza obiektem JSON."""


def ask_trainer(question):
    messages = [{"role": "user", "content": question}]

    for _ in range(MAX_STEPS):
        response = client.messages.create(
            model=MODEL,
            max_tokens=1000,
            system=SYSTEM_PROMPT,
            tools=TOOL_SCHEMAS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            break

        results = []
        for block in response.content:
            if block.type == "tool_use":
                # Log do terminala, żeby widzieć, jakie narzędzia wybrał agent
                print(f"[narzędzie] {block.name} {block.input}")
                output = TOOL_FUNCTIONS[block.name](**block.input)
                results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(output, ensure_ascii=False),
                    }
                )
        messages.append({"role": "user", "content": results})

    raw = "".join(block.text for block in response.content if block.type == "text").strip()

    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1]
        raw = raw.rsplit("```", 1)[0]

    return TrainerAnswer.model_validate_json(raw.strip())
