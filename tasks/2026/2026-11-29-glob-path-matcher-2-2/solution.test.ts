import test from "node:test";
import assert from "node:assert";
import { isMatch, matchPaths } from "./solution";

test("single star does not cross slashes", () => {
    assert.strictEqual(isMatch("src/*.ts", "src/index.ts"), true);
    assert.strictEqual(isMatch("src/*.ts", "src/sub/index.ts"), false);
});

test("double star crosses directory boundaries", () => {
    assert.strictEqual(isMatch("src/**/*.ts", "src/index.ts"), true);
    assert.strictEqual(isMatch("src/**/*.ts", "src/sub/dir/file.ts"), true);
    assert.strictEqual(isMatch("src/**/*.ts", "src/sub/file.js"), false);
});

test("question mark matches a single character", () => {
    assert.strictEqual(isMatch("file?.txt", "file1.txt"), true);
    assert.strictEqual(isMatch("file?.txt", "file12.txt"), false);
    assert.strictEqual(isMatch("file?.txt", "file/.txt"), false);
});

test("anchored matching", () => {
    assert.strictEqual(isMatch("a/b", "a/b"), true);
    assert.strictEqual(isMatch("a/b", "a/b/c"), false);
    assert.strictEqual(isMatch("a/b", "x/a/b"), false);
});

test("edge cases", () => {
    assert.strictEqual(isMatch("", ""), true);
    assert.strictEqual(isMatch("", "a"), false);
    assert.strictEqual(isMatch("**", "a/b/c"), true);
    assert.strictEqual(isMatch("a/**/b", "a/b"), true);
    assert.strictEqual(isMatch("a/**/b", "a/x/b"), true);
    assert.strictEqual(isMatch("a/**/b", "a/x/y/b"), true);
});
