# Node.js and TypeScript · LMX ABI 1

Use Node.js 18 or newer. In this directory run `npm install` for Koffi and
the TypeScript development tools. Set `LMX_LIBRARY` to the absolute path of
the Embedded shared library and run `npm test`. [test.ts](test.ts) uses
the declarations in [index.d.ts](index.d.ts).

~~~js
const { Context } = require('./index');
const c = new Context();
try {
  const doc = c.read('count: 0\n');
  doc.putLong('count', 1);
  console.log(doc.dumps());
  const request = 'message:\n    id: "list-1"\n    limit: 7200000\n    expression:\n        invoke:\n            method: "tools/list"\n';
  console.log(c.messageText(request));
} finally { c.close(); }
~~~

Use a context sequentially. Keep it open across requests to preserve actor
state. The optional `limit` in milliseconds can only raise the actor limit.
`messageText` copies the UTF-8 reply and releases its temporary values.
Use `message` for access to individual fields. `close` releases remaining
values. Use `release()` earlier in a loop. `view()` copies a Buffer.
Positions and occurrences start at zero. `asLong()` returns a number or bigint.

`do`, `bind` and `invoke` support native operations and attached methods.
Pass `null` to omit an argument and `c.create(Kind.NULL)` for an explicit
LMX null. `loaderCheck` and `loaderApply` return loader exit codes.
