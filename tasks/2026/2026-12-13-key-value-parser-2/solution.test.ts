import test from 'node:test';
import assert from 'node:assert';
import { parseText } from './solution';

test('parses simple key-value pairs', () => {
  const text = 'foo: bar\nbaz: qux\n';
  assert.deepStrictEqual(parseText(text), { foo: 'bar', baz: 'qux' });
});

test('ignores comments and empty lines', () => {
  const text = '# comment\n\nfoo: bar\n   \n# another\n';
  assert.deepStrictEqual(parseText(text), { foo: 'bar' });
});

test('skips lines without colon', () => {
  const text = 'foo: bar\ninvalid line\nbaz: qux\n';
  assert.deepStrictEqual(parseText(text), { foo: 'bar', baz: 'qux' });
});

test('handles multiple colons and trims whitespace', () => {
  const text = '  key1 : value1  \nkey2: value2: more\nkey1: override\n';
  assert.deepStrictEqual(parseText(text), { key1: 'override', key2: 'value2: more' });
});
