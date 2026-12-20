class RollingHash:
    'Rolling polynomial hash for fixed-size windows in a string.'
    BASE = 257
    MOD = 1_000_000_007

    def __init__(self, text: str, window_size: int):
        if window_size <= 0:
            raise ValueError('window_size must be positive')
        if window_size > len(text):
            raise ValueError('window_size cannot exceed text length')
        self.text = text
        self.window_size = window_size
        self._powers = [1] * (window_size + 1)
        for i in range(1, window_size + 1):
            self._powers[i] = (self._powers[i - 1] * self.BASE) % self.MOD
        self._index = 0
        self._hash = self._hash_window(text[:window_size])

    def _hash_window(self, s: str) -> int:
        h = 0
        for i, ch in enumerate(s):
            h = (h + ord(ch) * self._powers[self.window_size - 1 - i]) % self.MOD
        return h

    def hash(self) -> int:
        return self._hash

    def next(self) -> int:
        if self._index + self.window_size >= len(self.text):
            raise IndexError('no more windows')
        left = self.text[self._index]
        right = self.text[self._index + self.window_size]
        h = (self._hash - ord(left) * self._powers[self.window_size - 1]) % self.MOD
        h = (h * self.BASE + ord(right)) % self.MOD
        self._hash = h
        self._index += 1
        return self._hash
