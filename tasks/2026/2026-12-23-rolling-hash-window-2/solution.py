class RollingHash:
    def __init__(self, base=256, mod=10**9+7):
        self.base = base
        self.mod = mod
        self.hash_val = 0
        self.length = 0
        self.pow = 1  # base^(length-1) when length>0
        self.inv_base = pow(base, mod-2, mod)  # modular inverse

    def load(self, s):
        """Reset the window to contain exactly the characters of s."""
        self.hash_val = 0
        self.length = 0
        self.pow = 1
        for ch in s:
            self.append(ch)

    def append(self, ch):
        """Add a character to the right end of the current window."""
        self.hash_val = (self.hash_val * self.base + ord(ch)) % self.mod
        if self.length > 0:
            self.pow = (self.pow * self.base) % self.mod
        self.length += 1

    def skip(self, ch):
        """Remove the leftmost character of the current window (must be ch)."""
        if self.length == 0:
            raise ValueError("Cannot skip from an empty window")
        self.hash_val = (self.hash_val - ord(ch) * self.pow) % self.mod
        self.length -= 1
        if self.length > 0:
            self.pow = (self.pow * self.inv_base) % self.mod
        else:
            self.pow = 1

    def hash(self):
        """Return the hash of the current window."""
        return self.hash_val
