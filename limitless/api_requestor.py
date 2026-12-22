import requests
import limitless

from limitless import error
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
        api_token=None,
        # client=None,
        api_base=None,
    ):
        self.api_token = api_token or limitless.api_token
        self.api_base = api_base or limitless.api_base

    def request(self, http_method, url, params=None):
        rbody = self.request_raw(http_method, url, params)
        resp = self.interpret_response(rbody)
        return resp

    def request_raw(self, http_method, url, params=None):
        if url.startswith("/"):
            url = url[1:]  # Removes slash

        abs_url = "{api_base}{url}".format(
            api_base=self.api_base,
            url=url
        )
        headers = self.request_headers()
        method_to_use = getattr(requests, http_method.lower())
        query = dict(params) if params else {}
        if self.api_token:
            query["key"] = self.api_token

        return method_to_use(abs_url, headers=headers, params=query or None)

    def request_headers(self):
        headers = {
            "X-Access-Key": self.api_token,
        }
        return headers

    def interpret_response(self, rbody):
        rcode = rbody.status_code
        body = rbody.text

        try:
            resp = LimitlessResponse(body)
        except ValueError:
            if self._should_handle_code_as_error(rcode):
                self.handle_error_response(body, rcode, None)
            raise error.LimitlessError(
                "Invalid response body from API: %s (HTTP response code was %d)"
                % (body, rcode),
                rcode,
            )

        if self._should_handle_code_as_error(rcode):
            self.handle_error_response(body, rcode, resp.data)

        return resp

    def _should_handle_code_as_error(self, rcode):
        return not 200 <= rcode < 300

    def handle_error_response(self, rbody, rcode, resp):
        raise self.specific_api_error(rbody, rcode, resp)

    def specific_api_error(self, rbody, rcode, resp):
        message = self._error_message(resp, rbody)

        error_cls = MESSAGE_ERRORS.get(message)
        if error_cls is not None:
            return error_cls(message, rcode)
        if rcode == 429:
            return error.RateLimitError(message, rcode)
        if rcode == 404:
            return error.NotFoundError(message, rcode)
        return error.LimitlessError(message, rcode)

    def _error_message(self, resp, rbody):
        if isinstance(resp, str) and resp:
            return resp
        if rbody:
            return rbody
        return "Invalid response from API"
