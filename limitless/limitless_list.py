class LimitlessList(list):
    def __init__(self, items=None, last_response=None):
        super(LimitlessList, self).__init__(items or [])
        self.last_response = last_response
