
import unittest
from workflow import categorize_request, process_request


class TestWorkflow(unittest.TestCase):

    def test_sales_category(self):
        self.assertEqual(
            categorize_request("How can I increase sales?"),
            "Sales"
        )

    def test_marketing_category(self):
        # TODO: Write the assertion
        self.assertEqual(
            categorize_request("Promote my business on Instagram"),
            "Marketing"
        )

    def test_finance_category(self):
        # TODO: Write the assertion
        self.assertEqual(
            categorize_request("Help me manage expenses"),
            "Finance"
        )

    def test_customer_service_category(self):
        # TODO: Write the assertion
        self.assertEqual(
            categorize_request("A customer wants a refund"),
            "Customer Service"
        )

    def test_general_category(self):
        # TODO: Write the assertion
        self.assertEqual(
            categorize_request("How can I grow my business?"),
            "General"
        )

    def test_empty_request(self):
        # TODO: Check that process_request raises ValueError
        
        with self.assertRaises(ValueError):
            process_request("")


if __name__ == "__main__":
    unittest.main()
