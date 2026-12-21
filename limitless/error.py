class LimitlessError(Exception):
    def __init__(
        self,
        message=None,
        http_body=None,
        http_status=None,
        json_body=None,
        headers=None,
        code=None,
    ):
        super(LimitlessError, self).__init__(message)
        self._message = message
        self.http_body = http_body
        self.http_status = http_status
        self.json_body = json_body
        self.headers = headers or {}
        self.code = code

    def __str__(self):
        return self._message or ""

    @property
    def user_message(self):
        return self._message

    def __repr__(self):
        return "%s(message=%r, http_status=%r)" % (
            self.__class__.__name__,
            self._message,
            self.http_status,
        )


class InvalidAccessKeyError(LimitlessError):
    pass


class InvalidTournamentIdError(LimitlessError):
    pass


class TournamentNotFoundError(LimitlessError):
    pass


class GameNotFoundError(LimitlessError):
    pass


class NotFoundError(LimitlessError):
    pass


class RateLimitError(LimitlessError):
    pass
