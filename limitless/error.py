class LimitlessError(Exception):
    def __init__(self, message=None, http_status=None, headers=None):
        super(LimitlessError, self).__init__(message)
        self._message = message
        self.http_status = http_status
        self.headers = dict(headers) if headers else {}

    def __str__(self):
        return self._message or ""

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
