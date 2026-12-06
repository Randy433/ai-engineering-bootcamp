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


## Task 5: Automated Testing with Python `unittest`

### Objective
Test the AI Business Assistant's response validation and API request handling automatically, without depending on a live Ollama server.

### Concepts learned

- **`unittest`:** Python's built-in framework for writing and running automated tests.
- **`TestCase`:** Base class for creating test cases.
- **`assertEqual()`:** Checks whether two values are equal.
- **`assertRaises()`:** Checks whether a particular exception is raised.
- **`setUp()`:** Prepares reusable test data before each test method.
- **`unittest.mock`:** Simulates external dependencies during testing.
- **`Mock`:** Creates simulated objects and behaviours.
- **`patch`:** Temporarily replaces a dependency during a test.
- **`side_effect`:** Makes a mock raise an exception or produce different behaviours.
- **`return_value`:** Defines what a mock returns when called.

### Tests implemented

**Response validation tests**
1. Valid AI response.
2. Missing required key.
3. Invalid field type.
4. Invalid list item.

**API request tests**
5. Successful AI response.
6. HTTP error.
7. Invalid JSON response.
8. Request timeout.

### Important lesson

Automated tests help identify problems before users encounter them. Mocking allows external API behaviours to be simulated without making actual HTTP requests.

The testing structure follows:

1. Arrange — prepare test data and configure mocks.
2. Act — execute the function being tested.
3. Assert — verify the expected result or exception.

### Test result

- Total tests: 8
- Passed: 8
- Failed: 0

Command used:

```bash
python -m unittest -v test_business_assistant.py
```

### Day 4 outcome

Completed input validation, improved prompt design, structured JSON responses, AI response validation, error handling, and automated testing.

**Day 4 status: Completed.**