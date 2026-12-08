import unittest
from unittest.mock import patch

from main import generate_ticket


class TestRetryMechanism(unittest.TestCase):

    @patch("main.ask_ollama")
    def test_invalid_output_is_repaired(self, mock_ollama):

        invalid_output = """
        {
            "name": "Not provided",
            "category": "Shopping",
            "priority": "High",
            "sentiment": "Negative",
            "summary": "Customer has a problem with an order.",
            "suggested_response": "We will investigate your issue."
        }
        """

        corrected_output = """
        {
            "name": "Not provided",
            "category": "Delivery",
            "priority": "High",
            "sentiment": "Negative",
            "summary": "Customer reports a delayed order.",
            "suggested_response": "We apologize for the delay. We will check your order status and provide an update."
        }
        """

        mock_ollama.side_effect = [
            invalid_output,
            corrected_output
        ]

        result = generate_ticket(
            "My order has not arrived."
        )

        self.assertEqual(result.category, "Delivery")
        self.assertEqual(mock_ollama.call_count, 2)

        print("\nRetry test successful!")


if __name__ == "__main__":
    unittest.main()