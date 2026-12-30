import { Context, Value } from './index';

const c = new Context();
try {
    if (c.loaderCheck() !== 0) throw Error('Loader check failed');
    const doc: Value = c.read('count: 0\n');
    doc.putLong('count', BigInt(doc.get('count').asLong()) + 1n);
    if (doc.dumps().trim() !== 'count: 1') throw Error('Unexpected document');
    const text = c.messageText('message:\n    id: "list-1"\n    limit: 7200000\n    expression:\n        invoke:\n            method: "tools/list"\n');
    if (!text.includes('catalogue') || !text.includes('correlation("list-1")')) throw Error('Missing action');
} finally { c.close(); }
