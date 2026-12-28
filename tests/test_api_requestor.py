import unittest
from unittest.mock import Mock, patch

import limitless
from limitless.api_requestor import APIRequestor
from limitless.http_client import RequestsClient


class APIRequestorTimeoutTests(unittest.TestCase):
    def setUp(self):
        self._original_client = limitless.default_http_client
        limitless.default_http_client = None

    def tearDown(self):
        limitless.default_http_client = self._original_client

    def _ok_response(self):
        response = Mock()
        response.status_code = 200
        response.headers = {}
        response.text = "[]"
        return response

    @patch("limitless.http_client.requests.Session.request")
    def test_default_timeout_is_passed_to_requests(self, mock_request):
        mock_request.return_value = self._ok_response()

        APIRequestor().request("get", "tournaments")

        mock_request.assert_called_once()
        self.assertEqual(mock_request.call_args.kwargs["timeout"], 80)

    @patch("limitless.http_client.requests.Session.request")
    def test_default_http_client_timeout_override(self, mock_request):
        mock_request.return_value = self._ok_response()
        limitless.default_http_client = RequestsClient(timeout=30)

        APIRequestor().request("get", "tournaments")

        self.assertEqual(mock_request.call_args.kwargs["timeout"], 30)

    @patch("limitless.http_client.requests.Session.request")
    def test_requestor_client_timeout_override(self, mock_request):
        mock_request.return_value = self._ok_response()

        APIRequestor(client=RequestsClient(timeout=15)).request("get", "tournaments")

        self.assertEqual(mock_request.call_args.kwargs["timeout"], 15)


if __name__ == "__main__":
    unittest.main()
