import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from prompts import CONTEXT_MAP

app = FastAPI(title="Shadow Chase Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

FALLBACK_MESSAGES = {
    "chase_start": [
        ("Ele está logo atrás de você.", "normal"),
        ("Não olhe para trás.", "normal"),
        ("Corra. Corra mais rápido.", "whisper"),
    ],
    "player_died": [
        ("Você sempre soube que ia falhar.", "normal"),
        ("Descanse. Por um momento.", "whisper"),
    ],
    "level_start": [
        ("Bem-vindo. Ele já sabe que você chegou.", "normal"),
        ("Esta fase... ela muda as pessoas.", "whisper"),
    ],
    "level_complete": [
        ("Você sobreviveu. Por enquanto.", "normal"),
        ("Ele só deixou você passar.", "whisper"),
    ],
    "jump": [
        ("Saltar não vai te salvar.", "whisper"),
        ("Continue pulando. Ele também pula.", "normal"),
    ],
    "periodic_check": [
        ("Ele ainda está lá.", "whisper"),
        ("Não se sinta seguro.", "normal"),
        ("Ouço seus passos.", "whisper"),
        ("Continue. Se conseguir.", "normal"),
    ],
    "default": [
        ("Ele ainda está lá.", "whisper"),
        ("Não se sinta seguro.", "normal"),
        ("Ouço seus passos.", "whisper"),
        ("Continue. Se conseguir.", "normal"),
    ],
}


class GameState(BaseModel):
    player_state: str = "running"
    creature_distance: float = 500.0
    game_time: float = 0.0
    current_level: int = 1
    is_being_chased: bool = False
    last_error: str = ""
    event: Optional[str] = None


@app.post("/chat")
async def chat_endpoint(state: GameState):
    key = state.event if state.event in FALLBACK_MESSAGES else "default"
    msg, msg_type = random.choice(FALLBACK_MESSAGES[key])
    return {"message": msg, "type": msg_type}


@app.get("/health")
async def health_check():
    return {"status": "running", "game": "Shadow Chase"}
