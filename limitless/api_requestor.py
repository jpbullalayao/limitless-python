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

        return method_to_use(abs_url, headers=headers, params=params)

    def request_headers(self):
        headers = {
            "X-Access-Key": self.api_token,
        }
        return headers

    def interpret_response(self, rbody):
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
                body,
                rcode,
                None,
                rheaders,
            )

        if self._should_handle_code_as_error(rcode):
            self.handle_error_response(body, rcode, resp.data, rheaders)

        return resp

    def _should_handle_code_as_error(self, rcode):
        return not 200 <= rcode < 300

    def handle_error_response(self, rbody, rcode, resp, rheaders):
        raise self.specific_api_error(rbody, rcode, resp, rheaders)

    def specific_api_error(self, rbody, rcode, resp, rheaders):
        message = self._error_message(resp, rbody)
        err_kwargs = {
            "http_body": rbody,
            "http_status": rcode,
            "json_body": resp,
            "headers": rheaders,
        }

        error_cls = MESSAGE_ERRORS.get(message)
        if error_cls is not None:
            return error_cls(message, **err_kwargs)
        if rcode == 429:
            return error.RateLimitError(message, **err_kwargs)
        if rcode == 404:
            return error.NotFoundError(message, **err_kwargs)
        return error.LimitlessError(message, **err_kwargs)

    def _error_message(self, resp, rbody):
        if isinstance(resp, str) and resp:
            return resp
        if isinstance(resp, dict):
            for key in ("message", "error"):
                value = resp.get(key)
                if isinstance(value, str) and value:
                    return value
        if rbody:
            return rbody
        return "Invalid response from API"
