from limitless.limitless_object import LimitlessObject


class ListObject(LimitlessObject):
    def __init__(self, items=None):
        super(ListObject, self).__init__(None)
        self["data"] = list(items or [])

    def __iter__(self):
        return iter(self["data"])

    def __len__(self):
        return len(self["data"])

    def __getitem__(self, k):
        if isinstance(k, str):
            return super(ListObject, self).__getitem__(k)
        raise KeyError(
            "You tried to access the %s index, but ListObject types only "
            "support string keys. (HINT: List calls return an object with "
            "a 'data' field, which is the data array. You likely want to "
            "call .data[%s])" % (repr(k), repr(k))
        )
