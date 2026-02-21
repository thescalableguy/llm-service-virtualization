import json
import random

SPECIFIC_SENTENCE_RULES = {
    "please classify this document": json.dumps(
        {
            "task": "classification_clustering",
            "classes": ["finance", "risk", "compliance"],
            "cluster_id": 2,
            "confidence": 0.95,
        }
    ),
    "generate the correct sequence": json.dumps(
        {
            "task": "sequencing",
            "ordered_steps": [
                "ingest",
                "validate",
                "transform",
                "persist",
                "acknowledge",
            ],
            "confidence": 0.93,
        }
    ),
}


def estimate_tokens(text: str) -> int:
    if not text:
        return 0
    return max(1, int(len(text.split()) * 1.3))


def route_multimodal_response(prompt_text: str) -> str:
    p = prompt_text.lower()

    for sentence, response in SPECIFIC_SENTENCE_RULES.items():
        if sentence in p:
            return response

    if "classify" in p:
        return json.dumps(
            {
                "task": "classification_clustering",
                "classes": ["performance", "scalability"],
                "cluster_id": random.randint(1, 5),
            }
        )

    if "sequence" in p:
        return json.dumps(
            {
                "task": "sequencing",
                "ordered_steps": ["step1", "step2", "step3"],
            }
        )

    return "virtual_token " * 20
