import json


class LimitlessResponse(object):
    def __init__(self, body, code=None, headers=None):
        self.body = body
        self.code = code
        self.headers = headers or {}
        self.data = json.loads(body)
