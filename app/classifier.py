import json
import re
from app.groq_client import call_llm


def classify_intent(message: str):

    prompt = f"""
You are a strict intent classification engine.

ALLOWED INTENTS:
code
data
writing
career
unclear

RULES:
- Creative writing (poems, stories, jokes) → unclear
- Return ONLY a JSON object
- Format: {{"intent":"label","confidence":0.9}}

EXAMPLES:
User: "How do I sort a list in python?"
Output: {{"intent":"code","confidence":1.0}}

User: "Can you write me a poem about clouds?"
Output: {{"intent":"unclear","confidence":1.0}}

User: "Rewrite this sentence professionally"
Output: {{"intent":"writing","confidence":0.95}}

User message: "{message}"
"""

    try:
        response = call_llm(prompt)

        print(f"\n>>> CLASSIFIER LOG: '{message}' -> {response.strip()}")

        # remove markdown
        clean_text = re.sub(r'```json|```', '', response).strip()

        # extract JSON
        match = re.search(r'(\{.*?\}|\[.*?\])', clean_text, re.DOTALL)

        if not match:
            raise ValueError("No JSON found")

        json_data = json.loads(match.group())

        # handle list response
        result = json_data[0] if isinstance(json_data, list) else json_data

        intent = str(result.get("intent", "unclear")).lower()
        confidence = max(0.0, min(float(result.get("confidence", 0.0)), 1.0))

        return {
            "intent": intent,
            "confidence": confidence
        }

    except Exception as e:

        print(f">>> ERROR IN CLASSIFIER: {e}")

        return {
            "intent": "unclear",
            "confidence": 0.0
        }