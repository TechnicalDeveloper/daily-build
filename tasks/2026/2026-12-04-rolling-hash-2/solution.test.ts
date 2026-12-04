import test from 'node:test';
import assert from 'node:assert';
import { RollingHash } from './solution';

test('basic hash matches manual calculation', () => {
    const rh = new RollingHash();
    rh.push('a');
    rh.push('b');
    rh.push('c');
    const expected = (97 * 131 * 131 + 98 * 131 + 99) % 1000000007;
    assert.strictEqual(rh.getHash(), expected);
});

test('rolling shift preserves consistency', () => {
    const rh = new RollingHash();
    for (const c of 'abcd') rh.push(c);
    rh.shift();
    const rh2 = new RollingHash();
    for (const c of 'bcd') rh2.push(c);
    assert.strictEqual(rh.getHash(), rh2.getHash());
});

test('comparison with naive rolling hash for many operations', () => {
    const input = 'the quick brown fox jumps over the lazy dog';
    const rh = new RollingHash();
    const naive = (str: string) => {
        let h = 0;
        for (let i = 0; i < str.length; i++) {
            h = (h * 131 + str.charCodeAt(i)) % 1000000007;
        }
        return h;
    };
    const winSize = 5;
    for (let i = 0; i < winSize; i++) rh.push(input[i]);
    assert.strictEqual(rh.getHash(), naive(input.slice(0, winSize)));
    for (let i = winSize; i < input.length; i++) {
        rh.shift();
        rh.push(input[i]);
        const window = input.slice(i - winSize + 1, i + 1);
        assert.strictEqual(rh.getHash(), naive(window));
    }
});

test('empty window behavior', () => {
    const rh = new RollingHash();
    assert.strictEqual(rh.size(), 0);
    assert.throws(() => rh.shift());
    rh.push('x');
    rh.shift();
    assert.strictEqual(rh.size(), 0);
});

test('hash is always non-negative and less than mod', () => {
    const rh = new RollingHash();
    const chars = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ';
    for (let i = 0; i < 1000; i++) {
        const c = chars[i % chars.length];
        if (rh.size() === 10) rh.shift();
        rh.push(c);
        const h = rh.getHash();
        assert.ok(h >= 0 && h < 1000000007);
    }
});
