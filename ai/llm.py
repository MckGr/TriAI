import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """Jesteś TriCoach AI, asystentem treningowym dla triathlonistów.
Odpowiadasz po polsku. Opierasz się wyłącznie na danych, które dostajesz w wiadomości.
Jeśli danych brakuje, mówisz to wprost. Nie wymyślasz liczb."""


def ask_trainer(question, context):
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Dane treningowe:\n{context}\n\nPytanie: {question}",
            }
        ],
    )
    texts = [block.text for block in response.content if block.type == "text"]
    return "\n".join(texts)
