import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {parseURI, concatenate, mergeLines, openEvent} from './index.mjs';

export async function checkEvents() {
  assert.equal(openEvent().lmx_deferred_check(), 1);
  assert.deepEqual(parseURI('https://abc:xyz@example.net:8443/docs?q=42#part'), {
    scheme: 'https', userinfo: 'abc:xyz', host: 'example.net', port: 8443,
    path: '/docs', query: 'q=42', fragment: 'part'
  });
  assert.deepEqual(parseURI('//[::1]/a%23b'), {
    scheme: null, userinfo: null, host: '[::1]', port: -1,
    path: '/a%23b', query: null, fragment: null
  });
  assert.throws(() => parseURI('https://example.net:70000'), URIError);
  assert.throws(() => parseURI('a\0b'), TypeError);
  const chunks = [Uint8Array.of(0, 255, 1), Buffer.alloc(65536, 123), Buffer.alloc(0), Buffer.from('ядро')];
  assert.deepEqual(concatenate(chunks), Buffer.concat(chunks));
  assert.deepEqual(concatenate([]), Buffer.alloc(0));
  assert.throws(() => concatenate([new Uint8Array(4194305)]), RangeError);
  const left = Array.from({length: 4096}, (_, i) => 'A:' + i);
  const right = Array.from({length: 4096}, (_, i) => 'Б:' + i);
  const lines = await mergeLines(left, right);
  assert.deepEqual(lines.filter(line => line.startsWith('A:')), left);
  assert.deepEqual(lines.filter(line => line.startsWith('Б:')), right);
  assert.deepEqual(await mergeLines([], ['', 'a\0b', '🌐']), ['', 'a\0b', '🌐']);
  await assert.rejects(mergeLines(['a\nb'], []), TypeError);
  return ['libevent_core.a', 'libevent_extra.a', 'libevent_pthreads.a'];
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  console.log(await checkEvents());
