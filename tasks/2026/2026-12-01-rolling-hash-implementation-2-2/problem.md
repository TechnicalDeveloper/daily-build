# Rolling Hash Implementation

Implement a `RollingHash` class that supports efficient substring hashing using a polynomial rolling hash (base = 131, modulus = 1,000,000,007). The class should precompute prefix hashes and powers of the base to answer hash queries in O(1) time.

**Signature:**
```typescript
export class RollingHash {
  constructor(s: string);
  hash(start: number, length: number): number;
}
```

**Behavior:**
- `hash(start, length)` returns the hash of the substring `s.substr(start, length)` as a non‑negative integer modulo 1,000,000,007.
- For `length === 0`, return `0`.
- Throw an `Error` if `start` is negative, `length` is negative, or `start + length > s.length` (invalid range).

**Edge Cases:**
- Empty input string: constructor should still work; `hash(0,0)` returns `0`.
- Very long strings (up to 10^5 characters) should not overflow or produce incorrect results—use `BigInt` internally for safe arithmetic.
- Ensure that the result is converted to a plain JavaScript `number` (safe within the modulus).
