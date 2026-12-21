import unittest
from unittest.mock import Mock, patch

import requests

import limitless
from limitless.api_requestor import APIRequestor
from limitless.error import (
    APIConnectionError,
    APIError,
    AuthenticationError,
    InvalidRequestError,
    RateLimitError,
)


def _response(status_code, body, headers=None):
    response = Mock()
    response.status_code = status_code
    response.text = body
    response.headers = headers or {}
    return response


class InterpretResponseTests(unittest.TestCase):
    def setUp(self):
        self.requestor = APIRequestor()

    def test_success_returns_parsed_response(self):
        resp = self.requestor.interpret_response(
            _response(200, '[{"id": "PTCG"}]')
        )
        self.assertEqual(resp.data, [{"id": "PTCG"}])
        self.assertEqual(resp.code, 200)

    def test_invalid_access_key_raises_authentication_error(self):
        with self.assertRaises(AuthenticationError) as ctx:
            self.requestor.interpret_response(
                _response(400, '"Invalid Access Key"')
            )

        err = ctx.exception
        self.assertEqual(err.user_message, "Invalid Access Key")
        self.assertEqual(err.http_status, 400)
        self.assertEqual(err.json_body, "Invalid Access Key")

    def test_invalid_tournament_id_raises_invalid_request_error(self):
        with self.assertRaises(InvalidRequestError) as ctx:
            self.requestor.interpret_response(
                _response(400, '"Invalid tournament ID"')
            )

        self.assertEqual(ctx.exception.user_message, "Invalid tournament ID")
        self.assertEqual(ctx.exception.http_status, 400)

    def test_html_404_raises_invalid_request_error(self):
        with self.assertRaises(InvalidRequestError) as ctx:
            self.requestor.interpret_response(
                _response(404, "<html>Page not found</html>")
            )

        self.assertEqual(ctx.exception.http_status, 404)

    def test_rate_limit_raises_rate_limit_error(self):
        with self.assertRaises(RateLimitError) as ctx:
            self.requestor.interpret_response(
                _response(429, '"Too Many Requests"')
            )

        self.assertEqual(ctx.exception.http_status, 429)

    def test_server_error_raises_api_error(self):
        with self.assertRaises(APIError) as ctx:
            self.requestor.interpret_response(
                _response(500, '"Internal Server Error"')
            )

        self.assertEqual(ctx.exception.http_status, 500)

    def test_invalid_success_body_raises_api_error(self):
        with self.assertRaises(APIError):
            self.requestor.interpret_response(_response(200, "not-json"))


class RequestErrorTests(unittest.TestCase):
    @patch("limitless.api_requestor.requests.get")
    def test_network_failure_raises_api_connection_error(self, mock_get):
        mock_get.side_effect = requests.ConnectionError("boom")

        with self.assertRaises(APIConnectionError):
            APIRequestor().request("get", "games")

    @patch("limitless.api_requestor.requests.get")
    def test_get_decks_does_not_return_error_string(self, mock_get):
        mock_get.return_value = _response(400, '"Invalid Access Key"')

        with self.assertRaises(AuthenticationError):
            limitless.Game.get_decks(id="PTCG")


if __name__ == "__main__":
    unittest.main()
