import asyncio
import numpy as np

LATENCY_LOGNORMAL_MEAN = 6.0
LATENCY_LOGNORMAL_SIGMA = 0.4


async def simulate_latency_seconds():
    latency = float(
        np.random.lognormal(
            mean=LATENCY_LOGNORMAL_MEAN,
            sigma=LATENCY_LOGNORMAL_SIGMA,
        )
    )
    await asyncio.sleep(min(latency / 1000.0, 8.0))
