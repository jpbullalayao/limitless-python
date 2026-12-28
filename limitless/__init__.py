# API Resources
from limitless.api_resources import *
from limitless import error
from limitless.http_client import HTTPClient, RequestsClient, new_default_http_client
from limitless.list_object import ListObject

api_token = None
api_base = "https://play.limitlesstcg.com/api/"
default_http_client = None


def get_default_http_client():
    global default_http_client
    if default_http_client is None:
        default_http_client = new_default_http_client()
    return default_http_client
