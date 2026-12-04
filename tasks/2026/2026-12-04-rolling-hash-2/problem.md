# Rolling Hash Implementation

Implement a rolling hash (also known as a rolling checksum) that supports adding characters to the right and removing from the left, both in O(1) time. The class should maintain the current hash of the window under a polynomial rolling hash scheme: for a window of length L with characters c0, c1, ..., cL-1, the hash is (c0 * base^(L-1) + c1 * base^(L-2) + ... + cL-1) % mod.

Signature:

```typescript
export class RollingHash {
    constructor(base?: number, mod?: number);
    push(char: string): void;   // add char to the right of the window
    shift(): void;              // remove the leftmost char; throws if empty
    getHash(): number;          // current hash value, always in [0, mod-1]
    size(): number;             // current window length
}
```

The constructor accepts optional base and mod values (defaults: base = 131, mod = 1000000007).

Edge cases:
- Calling `shift()` on an empty hash must throw an Error.
- After many pushes and shifts, the hash must never be negative or exceed mod-1.
- The implementation must run in O(1) time for `push`, `shift`, `getHash`, and `size`.
