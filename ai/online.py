import os
import json
from copy import deepcopy
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)


def prepare_schema(schema):

    schema = deepcopy(schema)

    def update(node):

        if isinstance(node, dict):

            if node.get("type") == "object":
                node["additionalProperties"] = False
                node["required"] = list(
                    node.get("properties", {}).keys()
                )

            for value in node.values():
                update(value)

        elif isinstance(node, list):

            for item in node:
                update(item)

    update(schema)

    return schema


def generate_response(prompt, schema=None):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("No se ha configurado GROQ_API_KEY.")

    client = Groq(
        api_key=api_key,
        timeout=30.0,
        max_retries=0
    )

    options = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are LinguaAI, an expert English "
                    "teacher. Follow the evaluation criteria "
                    "carefully. Never invent student errors."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,
        "max_completion_tokens": 4096,
        "reasoning_effort": "low"
    }

    if schema:

        options["response_format"] = {
            "type": "json_schema",
            "json_schema": {
                "name": "linguaai_evaluation",
                "strict": True,
                "schema": prepare_schema(schema)
            }
        }

    response = client.chat.completions.create(**options)

    choice = response.choices[0]

    if choice.finish_reason != "stop":
        raise ValueError("La respuesta online esta incompleta.")

    result = choice.message.content

    if not result:
        raise ValueError("La IA online no ha generado respuesta.")

    if schema:
        return json.loads(result)

    return result.strip()
