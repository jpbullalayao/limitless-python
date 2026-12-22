from limitless.limitless_response import LimitlessResponse
from limitless.limitless_object import LimitlessObject
from limitless.limitless_list import LimitlessList


def convert_to_limitless_object(resp, cls=None):
    last_response = None
    if isinstance(resp, LimitlessResponse):
        last_response = resp
        resp = last_response.data

    if isinstance(resp, list):
        result = [
            convert_to_limitless_object(result, cls) for result in resp
        ]
    elif isinstance(resp, dict) and not isinstance(
        resp, LimitlessObject
    ):
        klass = cls or LimitlessObject
        result = klass.construct_from(resp)
    else:
        result = resp

    if last_response is not None:
        if isinstance(result, list):
            result = LimitlessList(result, last_response)
        elif isinstance(result, LimitlessObject):
            object.__setattr__(result, "last_response", last_response)

    return result
