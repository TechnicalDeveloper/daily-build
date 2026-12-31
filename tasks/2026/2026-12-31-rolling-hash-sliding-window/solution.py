MOD = 1_000_000_007
BASE = 256

class RollingHash:
    '''Polynomial rolling hash for a sliding window.'''

    def __init__(self, text: str, window_size: int):
        if not isinstance(text, str):
            raise TypeError('text must be a string')
        if not isinstance(window_size, int):
            raise TypeError('window_size must be an int')
        if window_size <= 0:
            raise ValueError('window_size must be positive')
        if window_size > len(text):
            raise ValueError('window_size cannot be larger than text')

        self.text = text
        self.window_size = window_size
        self.pos = 0
        self._hash = 0
        self._highest_power = pow(BASE, window_size - 1, MOD)

        for i in range(window_size):
            self._hash = (self._hash * BASE + ord(text[i])) % MOD

    def hash(self) -> int:
        '''Return the hash of the current window.'''
        return self._hash

    def slide(self) -> None:
        '''Move the window one character to the right.'''
        if self.pos + self.window_size >= len(self.text):
            raise IndexError('no further window to slide to')
        old = ord(self.text[self.pos])
        new = ord(self.text[self.pos + self.window_size])
        self._hash = ((self._hash - old * self._highest_power) % MOD)
        self._hash = (self._hash * BASE + new) % MOD
        self.pos += 1
