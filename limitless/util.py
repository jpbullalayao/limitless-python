from limitless.limitless_response import LimitlessResponse
from limitless.limitless_object import LimitlessObject


def convert_to_limitless_object(resp, cls=None):
    if isinstance(resp, LimitlessResponse):
        limitless_response = resp
        resp = limitless_response.data

    if isinstance(resp, list):
        return [
            convert_to_limitless_object(result, cls) for result in resp
        ]

    elif isinstance(resp, dict) and not isinstance(
        resp, LimitlessObject
    ):
        klass = cls or LimitlessObject
        return klass.construct_from(resp)

    else:
        return resp


def attach_last_response(result, response):
    if isinstance(result, LimitlessObject) and isinstance(
        response, LimitlessResponse
    ):
        object.__setattr__(result, "last_response", response)
    return result
