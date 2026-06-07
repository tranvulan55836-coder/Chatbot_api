from fastapi import FastAPI
from schemas import ChatRequest, ChatResponse
from memory import get_history, add_message
from llm import chat_with_ai

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI Chatbot API Running"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    history = get_history(req.user_id)

    # 用户消息加入 history
    add_message(req.user_id, "user", req.message)

    updated_history = get_history(req.user_id)

    # 调用 AI
    ai_response = chat_with_ai(updated_history)

    # AI 回复加入 history
    add_message(req.user_id, "assistant", ai_response)

    return ChatResponse(response=ai_response)
