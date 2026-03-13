# LLM Prompt Router

## Overview

The **LLM Prompt Router** is a FastAPI-based application that routes user prompts to specialized AI experts based on the detected intent of the request. The system first classifies the user’s message using a Large Language Model (LLM) and then forwards the request to the appropriate expert prompt to generate a final response.

The application is containerized using Docker and provides an API interface with automatic documentation through Swagger UI.

---
## System Architecture

![LLM Prompt Router Architecture](architecture.png)


## Key Features

* Intent classification using an LLM
* Routing requests to specialized AI expert prompts
* Four distinct expert personas
* Graceful handling of unclear user inputs
* JSON Lines logging of all requests
* Dockerized deployment
* API documentation using Swagger
* Error handling for malformed LLM responses

---

## Supported Expert Intents

The system routes requests to one of the following expert personas:

| Intent  | Expert Persona    | Description                                  |
| ------- | ----------------- | -------------------------------------------- |
| code    | Software Engineer | Programming help, debugging, algorithms      |
| data    | Data Analyst      | Data analysis, statistics, Python data tools |
| writing | Writing Assistant | Editing, grammar, and clarity improvement    |
| career  | Career Advisor    | Career guidance and interview preparation    |

If the intent cannot be determined, the system asks the user for clarification instead of guessing.

Example clarification response:

Could you clarify your request? Are you asking about coding, data analysis, writing, or career advice?

---

## System Architecture
```
User Request
↓
Intent Classification (LLM)
↓
Intent JSON Output
↓
Prompt Router
↓
Expert Prompt Selection
↓
LLM Response Generation
↓
API Response
↓
Logging (JSONL)
```
---

## Installation and Setup

### 1. Clone the Repository

```
git clone <repository-url>
cd llm-prompt-router
```

### 2. Configure Environment Variables

Create a `.env` file in the root directory:

```
GROQ_API_KEY=your_api_key_here
```

---

### 3. Run with Docker

Build and start the container:

```
docker-compose up --build
```

The API will start at:

```
http://localhost:8001
```

---

## API Documentation

Swagger documentation is available at:

```
http://localhost:8001/docs
```

This interface allows you to easily test the API.

---

## API Endpoint

### POST /chat

Routes a user prompt to the appropriate AI expert.

### Example Request

```json
{
 "message": "How do I sort a list in Python?"
}
```

### Example Response

```json
{
 "intent": "code",
 "confidence": 1.0,
 "response": "You can sort a list in Python using the sort() method or the sorted() function."
}
```

---

## Example Test Requests

### Coding

```json
{
 "message": "Write a Python function to reverse a string"
}
```

### Data Analysis

```json
{
 "message": "How do I calculate the mean of numbers using pandas?"
}
```

### Writing

```json
{
 "message": "Improve this paragraph: AI is very useful and used everywhere."
}
```

### Career Advice

```json
{
 "message": "How should I prepare for a software engineering interview?"
}
```

### Unclear Request

```json
{
 "message": "I need help"
}
```

---

## Logging

Every request and response is recorded in a JSON Lines file:

```
route_log.jsonl
```

Example log entry:

```json
{
 "intent": "code",
 "confidence": 1.0,
 "user_message": "How do I sort a list in Python?",
 "final_response": "You can sort a list using the sorted() function."
}
```

This logging mechanism enables monitoring, debugging, and auditing.

---

## Error Handling

The system includes safeguards to prevent crashes if the LLM returns invalid data. If the classifier returns malformed JSON, the system defaults to:

```
intent: "unclear"
confidence: 0.0
```

---

## Docker Commands

Start the application:

```
docker-compose up --build
```

Stop the application:

```
docker-compose down
```

---

## Environment Variables

| Variable     | Description                                 |
| ------------ | ------------------------------------------- |
| GROQ_API_KEY | API key used to access the Groq LLM service |

---

## Future Improvements

Potential improvements include:

* Response caching
* Rate limiting
* Multi-model routing
* Authentication and API keys
* Monitoring and metrics

---

## Conclusion

This project demonstrates how an LLM can be used to build an intelligent routing system that directs user queries to specialized AI experts. It highlights practical applications of prompt engineering, API design, and containerized deployment.
