import json
import urllib.request
import urllib.error

from pydantic import ValidationError
from schema import CustomerSupportTicket


MODEL = "qwen2.5:3b"
OLLAMA_URL = "http://localhost:11434/api/chat"
MAX_ATTEMPTS = 3


def ask_ollama(messages):

    payload = {
        "model": MODEL,
        "messages": messages,
        "format": CustomerSupportTicket.model_json_schema(),
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["message"]["content"]


def validate_output(raw_output):

    data = json.loads(raw_output)

    return CustomerSupportTicket.model_validate(data)


def generate_ticket(customer_message):

    messages = [
    {
        "role": "system",
        "content": """
You are a professional customer support classification assistant.

Follow these rules:

1. Never invent a customer's name.
   If the name is unavailable, use 'Not provided'.

2. Classify issues accurately:
   - Billing: Payment failures, duplicate charges, refunds.
   - Delivery: Delayed, missing, or damaged orders.
   - Technical Support: Application errors, login failures, bugs.
   - General Inquiry: Questions about services, instructions, or information.

3. Assign priority based on urgency:
   - High: Urgent problems or serious customer impact.
   - Medium: Problems requiring attention but not urgent.
   - Low: Routine questions and information requests.

4. Identify sentiment from the customer's message.

5. Provide a meaningful, complete suggested response.
   Never use vague responses such as 'We will look into it'.

Return data matching the required JSON schema.
"""
    },
    {
        "role": "user",
        "content": customer_message
    }
]

    for attempt in range(1, MAX_ATTEMPTS + 1):

        try:
            raw_output = ask_ollama(messages)
            ticket = validate_output(raw_output)

            print(f"\nValid output received on attempt {attempt}.")
            return ticket

        except (json.JSONDecodeError, ValidationError) as error:

            print(f"\nAttempt {attempt} failed validation.")

            messages.extend([
                {
                    "role": "assistant",
                    "content": raw_output if "raw_output" in locals() else ""
                },
                {
                    "role": "user",
                    "content": (
                        f"Your previous response was invalid: {error}\n"
                        "Correct the errors and return valid JSON matching "
                        "the required schema. Return JSON only."
                    )
                }
            ])

            # Avoid reusing a previous attempt's output if the next
            # model request fails before generating a response.
            raw_output = ""

        except (urllib.error.URLError, TimeoutError) as error:
            raise RuntimeError(
                "Could not connect to Ollama. Make sure Ollama is running."
            ) from error

    raise RuntimeError(
        f"Could not generate valid data after {MAX_ATTEMPTS} attempts."
    )


if __name__ == "__main__":

    customer_message = (
    "Could you explain how I can download my monthly invoice?"
)

    result = generate_ticket(customer_message)

    print("\nFINAL VALIDATED RESULT:")
    print(result.model_dump_json(indent=4))