from fastapi import APIRouter, HTTPException, status
from langchain_core.messages import HumanMessage
from langchain_openrouter import ChatOpenRouter

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.utils.config import settings

model = ChatOpenRouter(
    model=settings.OPENROUTER_MODEL,
    openrouter_api_key=settings.OPENROUTER_API_KEY,
    temperature=2,
    max_tokens=1024,
)

chat_router = APIRouter()


@chat_router.post(path="/chat", status_code=status.HTTP_200_OK)
async def chat(body: ChatRequest) -> ChatResponse:
    try:
        response = model.invoke(input=[HumanMessage(content=body.query)])
        return ChatResponse(response=response.content)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Model is under load, try again later! \nError: {e}",
        )
