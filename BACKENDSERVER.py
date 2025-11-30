# ==============================================================
#  JARVIS ULTRA BACKEND - FASTAPI SERVER
#  Full production version (AI, memory, PIN, voice-ready)
# ==============================================================

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import openai
import os
import uvicorn
import json
from datetime import datetime

# =============================
# CONFIG
# =============================
openai.api_key = os.getenv("OPENAI_API_KEY", "SK-SEM-DAS-SVUJ-KLIC")

JARVIS_PIN = "2580"

app = FastAPI(title="Jarvis Ultra Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =============================
# MEMORY SYSTEM
# =============================
MEMORY_FILE = "jarvis_memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=2, ensure_ascii=False)

def add_to_memory(role, text):
    memory = load_memory()
    memory.append({
        "role": role,
        "message": text,
        "timestamp": datetime.now().isoformat()
    })
    if len(memory) > 50:
        memory = memory[-50:]
    save_memory(memory)

# =============================
# API STRUCTURES
# =============================
class ChatRequest(BaseModel):
    message: str
    pin: str = ""

@app.get("/")
def home():
    return {"status": "Jarvis Ultra Backend running ✅"}

# =============================
# CHAT ENDPOINT
# =============================
@app.post("/api/chat")
async def chat(req: ChatRequest):
    msg = req.message.strip()
    pin = req.pin.strip()

    if not msg:
        return {"reply": "Zadej zprávu, bráško."}

    # PIN kontrola
    if pin and pin != JARVIS_PIN:
        return {"reply": "Špatný PIN, přístup odepřen ❌"}

    # Přidat do paměti
    add_to_memory("user", msg)
    memory = load_memory()

    # Sestavení kontextu
    context = [
        {"role": "system", "content": "You are Jarvis Ultra, Czech AI assistant with friendly street tone, helping Michal manage his projects and life."},
    ] + [{"role": m["role"], "content": m["message"]} for m in memory[-10:]] + [
        {"role": "user", "content": msg}
    ]

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=context,
            max_tokens=250,
            temperature=0.7
        )

        reply = response["choices"][0]["message"]["content"].strip()
        add_to_memory("jarvis", reply)
        return {"reply": reply}

    except Exception as e:
        return {"reply": f"⚠️ Chyba při komunikaci s AI: {e}"}

# =============================
# RUN SERVER
# =============================
if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000)