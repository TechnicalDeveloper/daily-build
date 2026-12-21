import test from "node:test";
import assert from "node:assert";
import { topologicalSort } from "./solution";

function isTopoOrder(order: string[], edges: [string, string][]): boolean {
  const pos = new Map<string, number>();
  order.forEach((node, idx) => pos.set(node, idx));
  for (const [from, to] of edges) {
    if (!pos.has(from) || !pos.has(to)) return false;
    if (pos.get(from)! > pos.get(to)!) return false;
  }
  return true;
}

test("sorts a linear graph", () => {
  const order = topologicalSort(["A", "B", "C"], [["A", "B"], ["B", "C"]]);
  assert.deepEqual(order, ["A", "B", "C"]);
});

test("sorts a diamond graph", () => {
  const nodes = ["A", "B", "C", "D"];
  const edges: [string, string][] = [["A", "B"], ["A", "C"], ["B", "D"], ["C", "D"]];
  const order = topologicalSort(nodes, edges);
  assert.strictEqual(order.length, 4);
  assert.deepEqual(order.slice().sort(), nodes.slice().sort());
  assert.ok(isTopoOrder(order, edges));
});

test("throws on cycle", () => {
  assert.throws(() => topologicalSort(["A", "B", "C"], [["A", "B"], ["B", "C"], ["C", "A"]]), /cycle/i);
});

test("sorts multiple disconnected components", () => {
  const nodes = ["A", "B", "C", "D"];
  const edges: [string, string][] = [["A", "B"], ["C", "D"]];
  const order = topologicalSort(nodes, edges);
  assert.strictEqual(order.length, 4);
  assert.deepEqual(order.slice().sort(), nodes.slice().sort());
  assert.ok(isTopoOrder(order, edges));
});

test("handles empty graph", () => {
  assert.deepEqual(topologicalSort([], []), []);
});

test("throws on self-loop", () => {
  assert.throws(() => topologicalSort(["A"], [["A", "A"]]), /cycle/i);
});
