# API Resources
from typing import Optional

from limitless.api_resources import *
from limitless import error
from limitless.http_client import HTTPClient, RequestsClient
from limitless.list_object import ListObject

api_token: Optional[str] = None
api_base: str = "https://play.limitlesstcg.com/api/"
default_http_client: Optional[HTTPClient] = None


def get_default_http_client() -> HTTPClient:
    global default_http_client
    if default_http_client is None:
        default_http_client = RequestsClient()
    return default_http_client
