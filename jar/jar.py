class Jar:
    def __init__(self, capacity=12):
        try:
            self._capacity = int(capacity)
            if self._capacity < 0:
                raise ValueError()
            self._size = 0
        except:
            raise ValueError()

    def __str__(self):
        output = ""
        for i in range(0, self._size):
            output += '🍪'
        return output

    def deposit(self, n):
        if self._size + n > self._capacity:
            raise ValueError()
        self._size += n

    def withdraw(self, n):
        if self._size - n < 0:
            raise ValueError()
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
        

