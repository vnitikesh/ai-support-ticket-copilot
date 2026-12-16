import os
import json
import httpx

from dotenv import load_dotenv
from pydantic import ValidationError

from app.schemas import TicketAnalysis
from app.prompts import SYSTEM_PROMPT

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

MODEL_NAME = os.getenv("MODEL_NAME", "llama3.2:3b")

def analyze_ticket(ticket:str) -> TicketAnalysis:
    if not ticket.strip():
        raise ValueError("Ticket cannot be empty")

    payload = {
        "model": MODEL_NAME,
        "messages":[
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            },
            {
                "role":"user",
                "content":ticket
            }
        ],
        "format":"json",
        "stream": False,
        "options":{
            "num_ctx": 2048
        }
    }

    try:
        with httpx.Client(timeout=120.0) as client:
            response = client.post(
                f"{OLLAMA_URL}/api/chat",
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            content = result["message"]["content"]

            parsed = json.loads(content)

            return TicketAnalysis.model_validate(parsed)

    except httpx.TimeoutException as exc:
        raise RuntimeError("LLM request timed out") from exc

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"LLM server returned HTTP {exc.response.status_code}"
        ) from exc

    except (json.JSONDecodeError, ValidationError) as exc:
        print(exc)
        raise RuntimeError(
            "LLM returned an validated response"
        ) from exc