import requests


class HTTPClient(object):
    """Base HTTP client that custom clients can inherit from."""

    name = None

    def request(self, method, url, headers=None, params=None):
        raise NotImplementedError("HTTPClient subclasses must implement request")


class RequestsClient(HTTPClient):
    name = "requests"

    def __init__(self, timeout=80, session=None):
        self.timeout = timeout
        self._session = session or requests.Session()

    def request(self, method, url, headers=None, params=None):
        return self._session.request(
            method,
            url,
            headers=headers,
            params=params,
            timeout=self.timeout,
        )


def new_default_http_client(*args, **kwargs):
    return RequestsClient(*args, **kwargs)
