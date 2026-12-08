import unittest
from pydantic import ValidationError
from schema import CustomerSupportTicket


class TestCustomerSupportTicket(unittest.TestCase):

    def test_valid_ticket(self):
        ticket = CustomerSupportTicket(
            name="Sowndarya",
            category="Billing",
            priority="High",
            sentiment="Negative",
            summary="Customer was charged twice for one subscription.",
            suggested_response="We apologize. We will investigate the duplicate charge."
        )

        self.assertEqual(ticket.category, "Billing")

    def test_invalid_category(self):
        with self.assertRaises(ValidationError):
            CustomerSupportTicket(
                name="Sowndarya",
                category="Shopping",
                priority="High",
                sentiment="Negative",
                summary="Customer was charged twice for one subscription.",
                suggested_response="We will investigate the duplicate charge."
            )

    def test_missing_field(self):
        with self.assertRaises(ValidationError):
            CustomerSupportTicket(
                name="Sowndarya",
                category="Billing",
                priority="High",
                sentiment="Negative",
                summary="Customer was charged twice for one subscription."
            )


if __name__ == "__main__":
    unittest.main()