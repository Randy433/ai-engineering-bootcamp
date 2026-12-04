# Day 4 — Building Reliable AI Applications

## What I worked on

Today, I improved the reliability and consistency of my AI Business Assistant.

### 1. Input validation
- Rejected empty and whitespace-only messages.
- Added a maximum input length of 1,000 characters.
- Tested valid and invalid user inputs.

### 2. Prompt engineering
- Refined the system prompt to focus on Nigerian micro and small businesses.
- Added clearer instructions for practical, actionable business advice.
- Included guidance against inventing statistics, prices, regulations, or facts.

### 3. Structured AI responses
- Configured Ollama to return JSON using JSON mode.
- Defined a consistent response structure with four fields:
  - `topic`
  - `summary`
  - `recommendations`
  - `next_steps`
- Used Python's `json.loads()` to parse the model's JSON response.

### 4. Response schema validation
- Checked that required fields are present.
- Verified expected Python data types.
- Added validation for string items inside recommendation and next-step lists.
- Handled invalid JSON and invalid response structures.

### Key concepts learned
- Difference between parsing an HTTP response with `response.json()` and parsing a JSON string with `json.loads()`.
- Difference between Python dictionaries and JSON strings.
- Why AI-generated responses need validation before an application uses them.
- Why conversation history must preserve the expected message structure.
- How to handle validation errors separately from HTTP request errors.

### Project outcome

The AI Business Assistant now has input validation, a more focused system prompt, structured JSON responses, and response schema validation.

### Next
- Add automated tests for the response-handling function.
- Continue improving application reliability.
