from functools import lru_cache

def glob_match(pattern: str, string: str) -> bool:
    @lru_cache(maxsize=None)
    def dp(i, j):
        if i == len(pattern):
            return j == len(string)
        if pattern[i] == '*':
            if i == len(pattern) - 1:
                return True
            for k in range(j, len(string)+1):
                if dp(i+1, k):
                    return True
            return False
        else:
            if j < len(string) and (pattern[i] == '?' or pattern[i] == string[j]):
                return dp(i+1, j+1)
            return False
    return dp(0, 0)
