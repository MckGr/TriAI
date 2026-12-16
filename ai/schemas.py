from pydantic import BaseModel, Field

class TrainerAnswer(BaseModel):
    answer: str = Field(description="Odpowiedz na pytanie po polsku")
    key_facts: list[str] = Field(description="Lista kluczowych faktów, które zostały użyte do odpowiedzi")
    warnings: list[str] = Field(description="Lista ostrzeżeń, jeśli dane były niekompletne lub niejednoznaczne")
   