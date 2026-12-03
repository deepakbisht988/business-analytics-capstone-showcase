
"""
Local LLM Business Insights Service.

Connects the existing Python business context service
to Qwen3 running locally through Ollama.

No paid API or external AI service is used.
"""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from analytics.services.ai_context import (
    build_ai_business_context_json,
)


OLLAMA_BASE_URL = "http://127.0.0.1:11434"
OLLAMA_CHAT_URL = f"{OLLAMA_BASE_URL}/api/chat"

OLLAMA_MODEL = "qwen3:0.6b"

REQUEST_TIMEOUT = 300

MODEL_OPTIONS = {
    "num_ctx": 2048,
    "num_predict": 256,
    "temperature": 0.2,
}


SYSTEM_PROMPT = """
You are a professional business intelligence analyst.

Your task is to explain verified business metrics clearly
and professionally to business managers.

STRICT RULES:

1. Use only the business information supplied by the user.
2. Never invent figures, percentages, trends or business facts.
3. Do not independently recalculate financial metrics.
4. Preserve the exact supplied financial values.
5. Distinguish verified facts from interpretations.
6. Do not claim that correlation proves causation.
7. If information is unavailable, state that clearly.
8. Do not expose personal customer information.
9. Do not execute or generate SQL or Python code.
10. Keep the answer concise, useful and professional.

Return only the final business analysis.
Do not include private reasoning or thinking content.
"""


def _post_to_ollama(payload):
    """
    Send a JSON request to the local Ollama API.
    """

    request_body = json.dumps(payload).encode("utf-8")

    request = Request(
        OLLAMA_CHAT_URL,
        data=request_body,
        headers={
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(
            request,
            timeout=REQUEST_TIMEOUT,
        ) as response:

            response_text = response.read().decode("utf-8")

            return json.loads(response_text)

    except HTTPError as exc:
        raise RuntimeError(
            f"Ollama API returned HTTP {exc.code}."
        ) from exc

    except URLError as exc:
        raise RuntimeError(
            "Could not connect to Ollama. "
            "Check whether Ollama is running locally."
        ) from exc

    except TimeoutError as exc:
        raise RuntimeError(
            "Ollama request timed out."
        ) from exc

    except json.JSONDecodeError as exc:
        raise RuntimeError(
            "Ollama returned an invalid JSON response."
        ) from exc


def check_ollama_connection():
    """
    Verify local Ollama availability and model installation.
    """

    request = Request(
        f"{OLLAMA_BASE_URL}/api/tags",
        headers={
            "Accept": "application/json",
        },
        method="GET",
    )

    try:
        with urlopen(
            request,
            timeout=15,
        ) as response:

            data = json.loads(
                response.read().decode("utf-8")
            )

    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(
            "Ollama is unavailable. "
            "Start Ollama and try again."
        ) from exc

    except json.JSONDecodeError as exc:
        raise RuntimeError(
            "Ollama returned invalid model information."
        ) from exc

    installed_models = [
        model.get("name", "")
        for model in data.get("models", [])
    ]

    if OLLAMA_MODEL not in installed_models:
        raise RuntimeError(
            f"Required model {OLLAMA_MODEL} is not installed. "
            "Download it using ollama pull."
        )

    return {
        "status": "connected",
        "model": OLLAMA_MODEL,
        "endpoint": OLLAMA_BASE_URL,
    }


def generate_business_summary():
    """
    Generate a business performance summary using
    verified Python metrics and the local LLM.

    Returns:
        str: Final AI-generated business summary.
    """

    # Confirm that the local model is available.
    check_ollama_connection()

    # Reuse the existing validated Python context.
    business_context = build_ai_business_context_json()

    user_prompt = (
        "Analyze the following verified business metrics.\n\n"
        "Prepare a concise executive business summary containing:\n"
        "1. Overall financial performance.\n"
        "2. Sales and profitability observations.\n"
        "3. Order and customer observations.\n"
        "4. Payment performance and any relevant discrepancy.\n"
        "5. Two practical recommendations supported by the data.\n\n"
        "Use only the supplied metrics. If the information does not "
        "support a conclusion, say so.\n\n"
        "BUSINESS CONTEXT:\n"
        f"{business_context}"
    )

    payload = {
        "model": OLLAMA_MODEL,

        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],

        "stream": False,

        # Disable unnecessary reasoning tokens.
        "think": False,

        "options": MODEL_OPTIONS,
    }

    result = _post_to_ollama(payload)

    message = result.get("message", {})
    answer = message.get("content", "")

    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError(
            "The local LLM returned an empty final answer."
        )

    return answer.strip()
