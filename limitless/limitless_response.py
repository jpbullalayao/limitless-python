import json


class LimitlessResponse(object):
    def __init__(self, body, code=None, headers=None):
        self.body = body
        self.code = code
        self.headers = dict(headers) if headers else {}
        self.data = json.loads(body)
