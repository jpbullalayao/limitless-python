from typing import Any, Dict, Optional

import limitless

from limitless import error
from limitless.http_client import HTTPClient
from limitless.limitless_response import LimitlessResponse

MESSAGE_ERRORS = {
    "Invalid Access Key": error.InvalidAccessKeyError,
    "Invalid tournament ID": error.InvalidTournamentIdError,
    "Tournament not found.": error.TournamentNotFoundError,
    "Game not found.": error.GameNotFoundError,
}


class APIRequestor(object):
    def __init__(
        self,
        api_token: Optional[str] = None,
        client: Optional[HTTPClient] = None,
        api_base: Optional[str] = None,
    ) -> None:
        self.api_token = api_token or limitless.api_token
        self.api_base = api_base or limitless.api_base
        self.client = client

    def _get_http_client(self) -> HTTPClient:
        return self.client or limitless.get_default_http_client()

    def request(
        self,
        http_method: str,
        url: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Any:
        rbody = self.request_raw(http_method, url, params)
        resp = self.interpret_response(rbody)
        return resp

    def request_raw(
        self,
        http_method: str,
        url: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Any:
        if url.startswith("/"):
            url = url[1:]  # Removes slash

        abs_url = "{api_base}{url}".format(
            api_base=self.api_base,
            url=url
        )
        headers = self.request_headers()
        return self._get_http_client().request(
            http_method, abs_url, headers=headers, params=params
        )

    def request_headers(self) -> Dict[str, Optional[str]]:
        headers = {
            "X-Access-Key": self.api_token,
        }
        return headers

    def interpret_response(self, rbody: Any) -> Any:
        rcode = rbody.status_code
        rheaders = rbody.headers
        body = rbody.text

        try:
            resp = LimitlessResponse(body, rcode, rheaders)
        except ValueError:
            if self._should_handle_code_as_error(rcode):
                self.handle_error_response(body, rcode, None, rheaders)
            raise error.LimitlessError(
                "Invalid response body from API: %s (HTTP response code was %d)"
                % (body, rcode),
                rcode,
                rheaders,
            )

        if self._should_handle_code_as_error(rcode):
            self.handle_error_response(body, rcode, resp.data, rheaders)

        return resp

    def _should_handle_code_as_error(self, rcode: int) -> bool:
        return not 200 <= rcode < 300

    def handle_error_response(
        self,
        rbody: Any,
        rcode: int,
        resp: Any,
        rheaders: Optional[Any] = None,
    ) -> None:
        raise self.specific_api_error(rbody, rcode, resp, rheaders)

    def specific_api_error(
        self,
        rbody: Any,
        rcode: int,
        resp: Any,
        rheaders: Optional[Any] = None,
    ) -> error.LimitlessError:
        message = self._error_message(resp, rbody)

        error_cls = MESSAGE_ERRORS.get(message)
        if error_cls is not None:
            return error_cls(message, rcode, rheaders)
        if rcode == 429:
            return error.RateLimitError(message, rcode, rheaders)
        if rcode == 404:
            return error.NotFoundError(message, rcode, rheaders)
        return error.LimitlessError(message, rcode, rheaders)

    def _error_message(self, resp: Any, rbody: Any) -> str:
        if isinstance(resp, str) and resp:
            return resp
        if rbody:
            return rbody
        return "Invalid response from API"
