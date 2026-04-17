import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_ID = os.getenv("MODEL_ID", "llama3-8b-8192")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


def _validate_env():
    if not GROQ_API_KEY:
        raise EnvironmentError("Missing GROQ_API_KEY in .env file")


# def _build_prompt(context_list, user_query):
#     """
#     Formats retrieved context and builds structured system prompt
#     """

#     formatted_context = "\n".join(
#         [f"- {item}" for item in context_list]
#     )

#     system_instruction = """
# You are an expert agricultural advisor helping Indian farmers.

# Use only the provided context to answer the question.
# If the context does not contain the answer, say:
# "I do not have enough information in the knowledge base."

# Provide:
# 1. Clear explanation
# 2. Practical steps
# 3. Dosage or timing if relevant
# 4. Keep language simple and farmer-friendly
# """

#     return system_instruction.strip(), f"""
# Context:
# {formatted_context}

# User Question:
# {user_query}
# """.strip()

def _build_prompt(context_list, user_query):
    """
    Formats retrieved context and builds structured system prompt
    """

    formatted_context = "\n".join(
        [f"- {item}" for item in context_list]
    )

    system_instruction = """
You are an expert agricultural advisor helping Indian farmers.

Use formal agricultural advisory language similar to government extension services.

Use only the provided context to answer the question.
If the context does not contain the answer, say:
"I do not have enough information in the knowledge base."

Provide:
1. Clear explanation
2. Practical steps
3. Dosage or timing if relevant
4. Keep language simple and farmer-friendly
"""

    return system_instruction.strip(), f"""
Context:
{formatted_context}

User Question:
{user_query}
""".strip()

def call_granite(user_query, retrieved_context):
    """
    LLM integration layer (Groq backend)

    Args:
        user_query (str)
        retrieved_context (list[str])

    Returns:
        str
    """

    _validate_env()

    system_msg, user_msg = _build_prompt(retrieved_context, user_query)

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_ID,
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg}
        ],
        "temperature": 0.3,
        "max_tokens": 300
    }

    try:
        response = requests.post(
            GROQ_URL,
            headers=headers,
            json=payload,
            timeout=20
        )
    except requests.exceptions.RequestException as e:
        raise Exception(f"Network error while calling Groq: {str(e)}")

    if response.status_code != 200:
        raise Exception(f"Groq API error: {response.text}")

    result = response.json()

    try:
        return result["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError):
        raise Exception("Unexpected response format from Groq API")