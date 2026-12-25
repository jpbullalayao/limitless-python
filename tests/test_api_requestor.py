import unittest
from unittest.mock import Mock, patch

import limitless
from limitless.api_requestor import APIRequestor


class APIRequestorTimeoutTests(unittest.TestCase):
    def setUp(self):
        self._original_timeout = limitless.timeout
        limitless.timeout = 80

    def tearDown(self):
        limitless.timeout = self._original_timeout

    def _ok_response(self):
        response = Mock()
        response.status_code = 200
        response.headers = {}
        response.text = "[]"
        return response

    @patch("limitless.api_requestor.requests.get")
    def test_default_timeout_is_passed_to_requests(self, mock_get):
        mock_get.return_value = self._ok_response()

        APIRequestor().request("get", "tournaments")

        mock_get.assert_called_once()
        self.assertEqual(mock_get.call_args.kwargs["timeout"], 80)

    @patch("limitless.api_requestor.requests.get")
    def test_module_timeout_override_is_passed_to_requests(self, mock_get):
        mock_get.return_value = self._ok_response()
        limitless.timeout = 30

        APIRequestor().request("get", "tournaments")

        self.assertEqual(mock_get.call_args.kwargs["timeout"], 30)

    @patch("limitless.api_requestor.requests.get")
    def test_requestor_timeout_override_is_passed_to_requests(self, mock_get):
        mock_get.return_value = self._ok_response()

        APIRequestor(timeout=15).request("get", "tournaments")

        self.assertEqual(mock_get.call_args.kwargs["timeout"], 15)


if __name__ == "__main__":
    unittest.main()
