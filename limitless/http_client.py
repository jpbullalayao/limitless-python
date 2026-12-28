from typing import Any, Mapping, Optional

import requests


class HTTPClient(object):
    """Base HTTP client that custom clients can inherit from."""

    name: Optional[str] = None

    def request(
        self,
        method: str,
        url: str,
        headers: Optional[Mapping[str, str]] = None,
        params: Optional[Mapping[str, Any]] = None,
    ) -> Any:
        raise NotImplementedError("HTTPClient subclasses must implement request")


class RequestsClient(HTTPClient):
    name = "requests"

    def __init__(
        self,
        timeout: float = 80,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.timeout = timeout
        self._session = session or requests.Session()

    def request(
        self,
        method: str,
        url: str,
        headers: Optional[Mapping[str, str]] = None,
        params: Optional[Mapping[str, Any]] = None,
    ) -> requests.Response:
        return self._session.request(
            method,
            url,
            headers=headers,
            params=params,
            timeout=self.timeout,
        )
