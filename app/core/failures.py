import random
from fastapi.responses import JSONResponse

FAILURE_RATE = 0.03


def maybe_inject_failure():
    if random.random() < FAILURE_RATE:
        return JSONResponse(
            status_code=500,
            content={"error": {"message": "Simulated failure"}},
        )
    return None
