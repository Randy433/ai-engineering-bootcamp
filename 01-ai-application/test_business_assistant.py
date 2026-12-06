import requests
import json
import unittest
from business_assistant_requests import validate_ai_response
from unittest.mock import patch, Mock
from business_assistant_requests import get_ai_response

class TestAIResponseValidation(unittest.TestCase):

    def test_valid_response(self):
        answer = {
            "topic": "Increasing sales",
            "summary": "Ways to attract more customers.",
            "recommendations": [
                "Use social media",
                "Offer discounts"
            ],
            "next_steps": [
                "Create a marketing plan",
                "Contact potential customers"
            ]
        }

        result = validate_ai_response(answer)

        self.assertEqual(result, answer)

    def test_missing_required_key(self):
        answer = {
            "summary": "Ways to attract customers.",
            "recommendations": [],
            "next_steps": []
        }

        with self.assertRaises(ValueError):
            validate_ai_response(answer)

    def test_invalid_field_type(self):
        answer = {
            "topic": "Increasing sales",
            "summary": "Ways to attract customers.",
            "recommendations": "Use social media",
            "next_steps": []
        }

        with self.assertRaises(ValueError):
            validate_ai_response(answer)

    def test_invalid_list_item(self):
        answer = {
            "topic": "Increasing sales",
            "summary": "Ways to attract customers.",
            "recommendations": [
                "Use social media",
                100
            ],
            "next_steps": []
        }

        with self.assertRaises(ValueError):
            validate_ai_response(answer)


class TestGetAIResponse(unittest.TestCase):

    def setUp(self):
        self.conversation_history = [
            {"role": "user", "content": "How can I increase sales?"}
        ]

    @patch("business_assistant_requests.requests.post")
    def test_http_error(self, mock_post):
        mock_response = Mock()

        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
            "500 Server Error"
        )

        mock_post.return_value = mock_response

        with self.assertRaises(requests.exceptions.HTTPError):
            get_ai_response(self.conversation_history)

    @patch("business_assistant_requests.requests.post")
    def test_invalid_json(self, mock_post):
        mock_response = Mock()

        mock_response.json.return_value = {
            "message": {
                "content": "this is not valid JSON"
            }
        }

        mock_post.return_value = mock_response

        with self.assertRaises(ValueError):
            get_ai_response(self.conversation_history)

    @patch("business_assistant_requests.requests.post")
    def test_request_timeout(self, mock_post):
        mock_post.side_effect = requests.exceptions.Timeout(
            "Request timed out"
        )

        with self.assertRaises(requests.exceptions.Timeout):
            get_ai_response(self.conversation_history)


    @patch("business_assistant_requests.requests.post")
    def test_successful_ai_response(self, mock_post):
        ai_response = {
            "topic": "Increasing sales",
            "summary": "Ways to attract more customers.",
            "recommendations": ["Use social media", "Offer discounts"],
            "next_steps": ["Create a marketing plan"]
        }

        mock_response = Mock()
        mock_response.json.return_value = {
            "message": {
                "content": json.dumps(ai_response)
            }
        }

        mock_post.return_value = mock_response

        result = get_ai_response(self.conversation_history)

        self.assertEqual(result, ai_response)
        mock_post.assert_called_once()

if __name__ == "__main__":
    unittest.main()
