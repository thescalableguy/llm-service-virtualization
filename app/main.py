from fastapi import FastAPI
from app.api.chat import router as chat_router
from app.middleware.logging import add_logging_middleware

app = FastAPI(title="Virtual Multimodal LLM Service")

add_logging_middleware(app)

app.include_router(chat_router)

@app.get("/health")
async def health():
    return {"status": "ok"}
