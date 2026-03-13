import json
import re
from datetime import datetime
from app.groq_client import call_llm
from app.classifier import classify_intent


# Load expert prompts
with open("app/prompts/prompts.json") as f:
    PROMPTS = json.load(f)


LOG_FILE = "app/logs/route_log.jsonl"


def clean_llm_response(text: str) -> str:
    """
    Clean formatting issues from LLM output
    """
    if not text:
        return ""

    # Convert escaped newlines
    text = text.replace("\\n", "\n")

    # Remove markdown code blocks
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

    # Remove bold markdown
    text = re.sub(r"\*\*", "", text)

    # Remove extra spaces
    text = text.strip()

    return text


def log_route(intent_data, message, response):
    """
    Append routing information to route_log.jsonl
    """

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "intent": intent_data["intent"],
        "confidence": intent_data["confidence"],
        "user_message": message,
        "final_response": response
    }

    with open(LOG_FILE, "a") as log_file:
        log_file.write(json.dumps(log_entry) + "\n")


def route_and_respond(message: str):

    # Step 1: classify intent
    intent_data = classify_intent(message)
    intent = intent_data["intent"]

    # Step 2: handle unclear intent
    if intent == "unclear":

        response = (
            "Can you clarify your request? "
            "Are you asking for help with coding, data analysis, writing assistance, "
            "or career advice?"
        )

        log_route(intent_data, message, response)

        return response, intent_data

    # Step 3: select expert prompt
    system_prompt = PROMPTS.get(intent, "")

    # Step 4: build final prompt
    final_prompt = f"""
{system_prompt}

IMPORTANT:
Provide a clear and helpful explanation.

Guidelines:
- Respond in plain text
- Avoid markdown formatting
- Explain the answer step-by-step if needed
- Include examples when useful
- Make the response practical and easy to understand

User question:
{message}
"""

    # Step 5: call LLM
    response = call_llm(final_prompt)

    # Step 6: clean response
    response = clean_llm_response(response)

    # Step 7: log routing decision
    log_route(intent_data, message, response)

    # Step 8: return result
    return response, intent_data