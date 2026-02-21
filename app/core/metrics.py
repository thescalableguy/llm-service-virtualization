from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter("virtual_llm_requests_total", "Total requests")
REQUEST_LATENCY = Histogram("virtual_llm_latency_seconds", "Latency")
TOKENS_GENERATED = Counter("virtual_llm_tokens_generated_total", "Tokens")
