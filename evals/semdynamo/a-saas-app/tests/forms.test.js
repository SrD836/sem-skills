const test = require('node:test');
const assert = require('node:assert');
const { createForm } = require('../src/forms');

test('createForm gives an id and a default title', () => {
  const form = createForm({});
  assert.strictEqual(form.title, 'Untitled');
  assert.ok(form.id > 0);
});
