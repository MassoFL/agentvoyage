import unittest
from unittest.mock import patch, MagicMock
import sys
import os
import requests

# Add the parent directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import search_web

class TestApp(unittest.TestCase):

    @patch('app.requests.get')
    def test_search_web_success(self, mock_get):
        # Create a mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = """
        <div class="result">
            <a class="result__a">Test Title 1</a>
            <a class="result__snippet">Test Snippet 1</a>
        </div>
        <div class="result">
            <a class="result__a">Test Title 2</a>
            <a class="result__snippet">Test Snippet 2</a>
        </div>
        """
        mock_get.return_value = mock_response

        # Call the function
        results = search_web("test query")

        # Assert the results
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['title'], "Test Title 1")
        self.assertEqual(results[0]['snippet'], "Test Snippet 1")
        self.assertEqual(results[1]['title'], "Test Title 2")
        self.assertEqual(results[1]['snippet'], "Test Snippet 2")

    @patch('app.requests.get')
    def test_search_web_failure(self, mock_get):
        # Configure the mock to raise a RequestException
        mock_get.side_effect = requests.exceptions.RequestException("Test Exception")

        # Call the function
        result = search_web("test query")

        # Assert the result
        self.assertEqual(result, "An error occurred: Test Exception")

if __name__ == '__main__':
    unittest.main()
