class RollingHash:
    def __init__(self, text: str, window_size: int, base: int = 256, mod: int = 10**9 + 7):
        if window_size < 0:
            raise ValueError("window_size must be non-negative")
        if window_size > len(text):
            raise ValueError("window_size exceeds text length")
        self.text = text
        self.window_size = window_size
        self.base = base
        self.mod = mod
        self.pow = pow(base, window_size - 1, mod) if window_size > 0 else 0
        self.current_hash = 0
        self.current_start = 0
        if window_size > 0:
            for ch in text[:window_size]:
                self.current_hash = (self.current_hash * base + ord(ch)) % mod

    def get_current_hash(self) -> int:
        return self.current_hash

    def slide(self) -> int:
        if self.window_size == 0:
            raise IndexError("Cannot slide with window_size 0")
        if self.current_start + self.window_size >= len(self.text):
            raise IndexError("No more characters to slide into")
        old_char = self.text[self.current_start]
        new_char = self.text[self.current_start + self.window_size]
        # Remove old character from front
        self.current_hash = (self.current_hash - ord(old_char) * self.pow) % self.mod
        # Shift left and add new character
        self.current_hash = (self.current_hash * self.base + ord(new_char)) % self.mod
        self.current_start += 1
        return self.current_hash

    def hash_at(self, start: int) -> int:
        if start < 0 or start + self.window_size > len(self.text):
            raise IndexError("Window out of bounds")
        h = 0
        for ch in self.text[start:start + self.window_size]:
            h = (h * self.base + ord(ch)) % self.mod
        return h
