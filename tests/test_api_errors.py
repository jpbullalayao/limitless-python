import unittest
from unittest.mock import Mock, patch

import limitless
from limitless.api_requestor import APIRequestor
from limitless.error import (
    GameNotFoundError,
    InvalidAccessKeyError,
    InvalidTournamentIdError,
    LimitlessError,
    NotFoundError,
    RateLimitError,
    TournamentNotFoundError,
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

    def test_invalid_access_key_raises_invalid_access_key_error(self):
        with self.assertRaises(InvalidAccessKeyError) as ctx:
            self.requestor.interpret_response(
                _response(400, '"Invalid Access Key"')
            )

        err = ctx.exception
        self.assertEqual(err.user_message, "Invalid Access Key")
        self.assertEqual(err.http_status, 400)
        self.assertEqual(err.json_body, "Invalid Access Key")

    def test_invalid_tournament_id_raises_invalid_tournament_id_error(self):
        with self.assertRaises(InvalidTournamentIdError) as ctx:
            self.requestor.interpret_response(
                _response(400, '"Invalid tournament ID"')
            )

        self.assertEqual(ctx.exception.user_message, "Invalid tournament ID")
        self.assertEqual(ctx.exception.http_status, 400)

    def test_tournament_not_found_raises_tournament_not_found_error(self):
        with self.assertRaises(TournamentNotFoundError) as ctx:
            self.requestor.interpret_response(
                _response(400, '"Tournament not found."')
            )

        self.assertEqual(ctx.exception.user_message, "Tournament not found.")

    def test_game_not_found_raises_game_not_found_error(self):
        with self.assertRaises(GameNotFoundError) as ctx:
            self.requestor.interpret_response(
                _response(400, '"Game not found."')
            )

        self.assertEqual(ctx.exception.user_message, "Game not found.")

    def test_html_404_raises_not_found_error(self):
        with self.assertRaises(NotFoundError) as ctx:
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

    def test_unknown_error_raises_limitless_error(self):
        with self.assertRaises(LimitlessError) as ctx:
            self.requestor.interpret_response(
                _response(500, '"Internal Server Error"')
            )

        self.assertEqual(ctx.exception.http_status, 500)
        self.assertIs(type(ctx.exception), LimitlessError)

    def test_invalid_success_body_raises_limitless_error(self):
        with self.assertRaises(LimitlessError):
            self.requestor.interpret_response(_response(200, "not-json"))


class RequestErrorTests(unittest.TestCase):
    @patch("limitless.api_requestor.requests.get")
    def test_get_decks_does_not_return_error_string(self, mock_get):
        mock_get.return_value = _response(400, '"Invalid Access Key"')

        with self.assertRaises(InvalidAccessKeyError):
            limitless.Game.get_decks(id="PTCG")


if __name__ == "__main__":
    unittest.main()
