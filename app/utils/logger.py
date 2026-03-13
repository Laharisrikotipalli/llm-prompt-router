import json
from datetime import datetime


def log_route(intent_data, user_message, response):

    log = {
        "timestamp": str(datetime.now()),
        "intent": intent_data["intent"],
        "confidence": intent_data["confidence"],
        "user_message": user_message,
        "final_response": response
    }

    with open("app/logs/route_log.jsonl", "a") as f:
        f.write(json.dumps(log) + "\n")