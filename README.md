# AI Engineering Bootcamp

A hands-on learning journey focused on developing practical AI engineering skills through real-world projects.

## Objectives

- Develop AI-powered applications.
- Work with Large Language Models (LLMs).
- Build AI agents and workflow automations.
- Integrate REST APIs and external services.
- Learn Retrieval-Augmented Generation (RAG).
- Evaluate, test, and document AI systems.

## Technology Stack

- Python
- Ollama API
- FastAPI
- SQLite
- Git and GitHub
- LangChain
- LangGraph
- n8n

## Project Portfolio

| No. | Project | Focus |
|---|---|---|
| 1 | AI Business Assistant | AI application development |
| 2 | Workflow Automation Agent | Workflow automation |
| 3 | API Integration Agent | API integration |
| 4 | Research Assistant Agent | AI research |
| 5 | Client Support Agent | AI customer support |
| 6 | LLM Evaluation Lab | AI evaluation |
| 7 | AI Technical Tutor | AI tutoring |

## Repository Structure

```text
ai-engineering-bootcamp/
├── 01-ai-application/
├── docs/
│   └── learning-notes/
├── .gitignore
├── requirements.txt
└── README.md
```

## Learning Approach

Each project follows a guided development process:

1. Understand the concept.
2. Study practical examples.
3. Implement the solution.
4. Test and debug.
5. Document the work.
6. Push progress to GitHub.

## Progress

- [x] Day 1 — Development environment and GitHub setup
- [ ] Day 2 — AI Business Assistant

---

**Goal:** Build practical AI engineering skills through consistent learning, implementation, and documentation.


## Day 2 — First AI Application and API Integration

**Status:** Completed

### What I learned
- AI Engineering fundamentals and LLM inference.
- How AI applications communicate with LLMs through APIs.
- HTTP methods, endpoints, JSON and API authentication.
- Using the OpenAI SDK to connect Python to an LLM.
- Using the Requests library to make direct HTTP requests.
- Running local LLMs with Ollama.
- Handling connection errors, timeouts and HTTP errors.

### Project: Nigerian AI Business Assistant

Built an initial AI Business Assistant for Nigerian small businesses using:

- Python
- Ollama
- Llama 3.2 (1B)
- OpenAI Python SDK
- Requests

### Project files

- `01-ai-application/business_assistant.py`
- `01-ai-application/business_assistant_requests.py`

### Learning notes

[Day 2 Learning Notes](docs/learning-notes/day-02.md)


### Day 4 — Building Reliable AI Applications

- Implemented user input validation.
- Improved system prompt design for Nigerian small businesses.
- Introduced structured JSON responses using Ollama's JSON Schema support.
- Implemented AI response validation.
- Added error handling for connection failures, timeouts, HTTP errors, and invalid JSON.
- Created automated unit tests using `unittest`, `Mock`, and `patch`.
- Successfully passed all 8 automated tests.