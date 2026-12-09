# AI Workflow Automation Agent

## Overview

An AI-powered workflow automation agent designed to help Nigerian small businesses process everyday business requests.

The application uses Python for workflow logic and Ollama (`llama3.2:1b`) for AI-generated summaries and recommendations.

## Features

- Business request categorization.
- AI-generated summaries.
- AI-generated business recommendations.
- Structured JSON output.
- Input validation.
- Exception handling.
- Nigerian small-business context.

## Supported Categories

- Sales
- Marketing
- Finance
- Customer Service
- General

## Technology Stack

- Python
- Ollama
- Llama 3.2 (1B)
- Requests
- JSON
- Git and GitHub

## Workflow Architecture

1. User submits a business request.
2. Python validates the input.
3. The categorization function identifies the request category.
4. The application sends the request to Ollama.
5. The LLM generates structured JSON containing a summary and response.
6. Python parses the JSON.
7. The application displays the final result.

## Project Structure

```text
workflow-agent/
├── main.py
├── workflow.py
├── prompts.py
├── config.py
├── requirements.txt
├── README.md
└── examples/
```

## Running the Application

1. Activate your Python virtual environment.
2. Ensure Ollama is running.
3. Ensure the `llama3.2:1b` model is available.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run:

```bash
python main.py
```

## Current Status

Core workflow implemented and manually tested across Sales, Marketing, Customer Service and General business requests.