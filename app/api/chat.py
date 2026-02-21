import time
import uuid
from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.models.schemas import (
    ChatCompletionRequest,
    ChatCompletionResponse,
    Choice,
    AssistantMessage,
    Usage,
)
from app.services.extractor import extract_text_and_image
from app.services.router import route_multimodal_response, estimate_tokens
from app.core.metrics import REQUEST_COUNT, REQUEST_LATENCY, TOKENS_GENERATED
from app.core.failures import maybe_inject_failure
from app.core.config import simulate_latency_seconds
from app.utils.streaming import stream_generator

router = APIRouter(prefix="/v1")


@router.post("/chat/completions", response_model=ChatCompletionResponse)
async def chat_completions(req: ChatCompletionRequest):
    REQUEST_COUNT.inc()
    start_time = time.time()

    failure = maybe_inject_failure()
    if failure:
        return failure

    # simulate latency
    await simulate_latency_seconds()

    prompt_text, _ = extract_text_and_image(req.messages)
    response_text = route_multimodal_response(prompt_text)

    prompt_tokens = estimate_tokens(prompt_text)
    completion_tokens = estimate_tokens(response_text)
    TOKENS_GENERATED.inc(completion_tokens)

    request_id = f"chatcmpl-{uuid.uuid4()}"

    if req.stream:
        return StreamingResponse(
            stream_generator(response_text, request_id),
            media_type="text/event-stream",
        )

    REQUEST_LATENCY.observe(time.time() - start_time)

    return ChatCompletionResponse(
        id=request_id,
        created=int(time.time()),
        choices=[Choice(message=AssistantMessage(content=response_text))],
        usage=Usage(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,
        ),
    )
