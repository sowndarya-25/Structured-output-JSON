# Structured-output-JSON

## Project Overview

Structured Output JSON is a Python-based project that uses a locally running Large Language Model (LLM) to convert unstructured customer support messages into structured, validated JSON data.

The project uses Ollama with the Qwen 2.5 3B model and Pydantic to ensure that generated outputs follow a predefined schema.

It also implements an automatic retry and repair mechanism to handle invalid model responses.

## Technologies Used

- Python
- Ollama
- Qwen 2.5 3B
- Pydantic
- JSON
- Unittest

## Project Structure

```text
structured-output-json/
│
├── main.py
├── schema.py
├── test_schema.py
├── test_retry.py
├── requirements.txt
└── README.md
```

## How It Works

1. The user provides a customer support message.
2. The Qwen model analyzes the message through Ollama.
3. The model generates structured JSON according to the Pydantic schema.
4. Pydantic validates the generated data.
5. If validation fails, the application sends correction instructions to the model.
6. The application retries up to three times.
7. Only validated, typed data is returned successfully.

## JSON Schema Fields

| Field | Description |
|---|---|
| name | Customer's name |
| category | Type of customer issue |
| priority | Issue urgency |
| sentiment | Customer sentiment |
| summary | Short issue description |
| suggested_response | Suggested customer support reply |

### Allowed Categories

- Billing
- Delivery
- Technical Support
- General Inquiry

### Allowed Priorities

- High
- Medium
- Low

### Allowed Sentiments

- Positive
- Negative
- Neutral

## Installation

### 1. Install Python

Python 3.10 or later is recommended.

### 2. Install Ollama

Download and install Ollama.

### 3. Download the model

Run:

```bash
ollama pull qwen2.5:3b
```

### 4. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd structured-output-json
```

### 5. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 6. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Make sure Ollama is running, then execute:

```bash
python main.py
```

The application will classify the customer support message and display validated JSON.

## Running Tests

Run the complete test suite:

```bash
python -m unittest discover -v
```

The tests cover:

- Valid data acceptance.
- Invalid category rejection.
- Missing required field rejection.
- Automatic retry and repair after invalid model output.

## Error Handling

The application uses Pydantic validation to reject incorrect data.

When validation fails, the application sends the validation error back to the model and requests corrected JSON.

The retry mechanism allows a maximum of three attempts. If all attempts fail, the application raises an error instead of returning invalid data.

## Key Learning Outcomes

- Understanding structured LLM outputs.
- Defining JSON schemas using Pydantic.
- Validating model-generated data.
- Handling invalid JSON responses.
- Implementing automatic retry and repair mechanisms.
- Testing applications using Python's unittest framework.

## Project Objective

The objective is to make LLM-generated data more reliable and suitable for integration into Python applications by combining structured generation, strict validation, and error recovery.