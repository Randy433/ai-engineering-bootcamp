# Day 5 — Workflow Automation Agent

## Objective

Build a Python-based AI workflow automation agent that receives business requests, categorizes them, processes them with an LLM, and returns structured results.

## Concepts Learned

### 1. Workflow Automation

A workflow is a sequence of connected tasks that transforms input into a useful output.

### 2. Request Categorization

Used Python dictionaries, loops, and keyword matching to classify business requests.

Example:

```python
if keyword in request:
    return category
```

### 3. Function Integration

Connected multiple reusable functions into one processing pipeline.

### 4. LLM Integration

Used Python Requests to communicate with the Ollama API.

### 5. Structured JSON Output

Configured the LLM to return JSON and used:

```python
json.loads(ai_content)
```

to convert the JSON string into a Python dictionary.

### 6. Input Validation

Used `.strip()` to detect empty or whitespace-only requests.

### 7. Exception Handling

Used `try` and `except` to handle invalid input gracefully.

### 8. Debugging and Testing

Identified and corrected a categorization issue by expanding the Customer Service keyword list.

## Key Technical Lessons

- `response.json()` converts an HTTP response into a Python object.
- `json.loads()` converts a JSON string into a Python object.
- One AI request can generate multiple structured fields.
- Python can handle deterministic tasks while an LLM handles language generation.
- Keyword-based categorization depends on the keywords and phrases provided.

## Challenges Encountered

1. Incorrect JSON parsing.
2. Calling the LLM twice unnecessarily.
3. Displaying nested JSON as plain text.
4. Empty input causing an unhandled exception.
5. Customer Service requests being incorrectly classified as General.

## Solutions

- Parsed the AI-generated content rather than the entire HTTP response.
- Reused one AI result for both summary and response.
- Added graceful exception handling.
- Expanded Customer Service keywords.

## Day 5 Outcome

Successfully built a working AI workflow automation agent using Python and a locally running LLM.

## Next Learning Objective

Explore n8n and understand how visual workflow automation tools can connect applications, APIs, and AI services.