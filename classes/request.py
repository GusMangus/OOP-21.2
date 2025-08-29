class Request:
    def __init__(self, data):
        self._data = data.split()
        self._from = self._data[4]
        self._to = self._data[6]
        self._amount = self._data[1]
        self._product = self._data[2]


    @property
    def from_(self):
        return self._from

    @property
    def to_(self):
        return self._to

    @property
    def amount_(self):
        return int(self._amount)

    @property
    def product_(self):
        return self._product

