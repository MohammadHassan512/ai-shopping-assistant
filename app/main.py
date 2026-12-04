from fastapi import FastAPI
from pydantic import BaseModel
from app.chat import reply

app = FastAPI()

class Msg(BaseModel):
    message: str

@app.post("/chat")
def chat(m: Msg):
    return {"reply": reply(m.message)}
