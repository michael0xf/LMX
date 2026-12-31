'use strict';
const assert = require('node:assert/strict');
const { Context, LmxError } = require('./index');

const request = `message:
    id: "compact"
    limit: 7200000
    expression:
        invoke:
            method: "tools/list"
`;
const c = new Context();
try {
    const doc = c.read('pages: 41\n');
    doc.putLong('pages', BigInt(doc.get('pages').asLong()) + 1n);
    const result = doc.dumps().trim();
    assert.equal(result, 'pages: 42');
    assert.throws(() => c.messageText(request), e => e instanceof LmxError && e.code === 12);
    console.log(result);
} finally {
    c.close();
}
