import test from "node:test";
import assert from "node:assert";
import { topologicalSort } from "./solution";

test("simple DAG", () => {
    const edges: [string, string][] = [
        ["a", "b"],
        ["a", "c"],
        ["b", "d"],
        ["c", "d"]
    ];
    const order = topologicalSort(edges);
    assert.deepStrictEqual(order, ["a", "b", "c", "d"]);
});

test("linear chain", () => {
    const edges: [string, string][] = [
        ["a", "b"],
        ["b", "c"]
    ];
    assert.deepStrictEqual(topologicalSort(edges), ["a", "b", "c"]);
});

test("cycle throws", () => {
    const edges: [string, string][] = [
        ["a", "b"],
        ["b", "a"]
    ];
    assert.throws(() => topologicalSort(edges), /cycle/);
});

test("disconnected components", () => {
    const edges: [string, string][] = [
        ["a", "b"],
        ["c", "d"]
    ];
    const order = topologicalSort(edges);
    assert.strictEqual(order.length, 4);
    assert.ok(order.indexOf("a") < order.indexOf("b"));
    assert.ok(order.indexOf("c") < order.indexOf("d"));
});

test("empty edges", () => {
    assert.deepStrictEqual(topologicalSort([]), []);
});
