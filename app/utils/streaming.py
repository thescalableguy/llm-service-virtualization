import asyncio
import json
import random


async def stream_generator(full_text: str, request_id: str):
    words = full_text.split()

    for word in words:
        chunk = {
            "id": request_id,
            "object": "chat.completion.chunk",
            "choices": [
                {
                    "index": 0,
                    "delta": {"content": word + " "},
                    "finish_reason": None,
                }
            ],
        }
        yield f"data: {json.dumps(chunk)}\n\n"
        await asyncio.sleep(random.uniform(0.02, 0.08))

    yield "data: [DONE]\n\n"
