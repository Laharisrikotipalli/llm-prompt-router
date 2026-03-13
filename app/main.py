from fastapi import FastAPI
from pydantic import BaseModel

from app.router import route_and_respond
from app.utils.logger import log_route

app = FastAPI()


class UserMessage(BaseModel):
    message: str


@app.post("/chat")
def chat(msg: UserMessage):

    response, intent_data = route_and_respond(msg.message)

    log_route(intent_data, msg.message, response)

    return {
        "intent": intent_data,
        "response": response
    }