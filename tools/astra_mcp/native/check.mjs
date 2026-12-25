// Run from the repository root. Node is only the external protocol client.
// node tools/astra_mcp/native/check.mjs /absolute/path/to/lmx
import assert from 'node:assert/strict'
import { execFileSync, spawn } from 'node:child_process'
import { createHash } from 'node:crypto'
import { once } from 'node:events'
import { readFileSync, realpathSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { createInterface } from 'node:readline'

const root = realpathSync('.')
const read = path => readFileSync(root + '/' + path, 'utf8')
const registry = JSON.parse(read('tools/astra_mcp/native/tools.json'))
const binary = realpathSync(process.argv[2])
// Exercise the same native entry point as prepare_case.sh, with no interpreter on PATH.
const closure = execFileSync(binary, ['--case-closure', 'lmx-dev/kernel-3/tests', 'atoms_in_graph.lm2'],
  {env: {PATH: ''}, encoding: 'utf8', timeout: 30000})
assert.deepEqual(closure.trim().split('\n'), ['atoms_in_graph.lm2', 'test_file.lm2'])
const child = spawn(binary, [], {
  env: { LMX_MCP_ROOT: root, PATH: '' },
  cwd: tmpdir(),
  stdio: ['pipe', 'pipe', 'inherit'],
})
const closed = once(child, 'close')
const lines = createInterface({ input: child.stdout })[Symbol.asyncIterator]()
const timer = setTimeout(() => child.kill('SIGKILL'), 120_000)

const request = (id, method, params) => ({ jsonrpc: '2.0', id, method, params })
const call = (id, name, args) => request(id, 'tools/call', { name, arguments: args })
function send(...messages) {
  child.stdin.write(messages.map(message => JSON.stringify(message) + '\n').join(''))
}
async function reply(id, code) {
  const { done, value } = await lines.next()
  assert(!done, 'unexpected EOF waiting for request ' + id)
  const message = JSON.parse(value)
  assert.equal(message.jsonrpc, '2.0')
  assert.equal(message.id, id, value.slice(0, 300))
  assert.equal(message.error?.code, code, value.slice(0, 300))
  assert.equal('result' in message, code === undefined)
  return message.result
}
async function tool(id, error = false) {
  const result = await reply(id)
  assert.equal(result.isError, error, JSON.stringify(result).slice(0, 300))
  assert.equal(result.content.length, 1)
  assert.equal(result.content[0].type, 'text')
  assert.deepEqual(JSON.parse(result.content[0].text), result.structuredContent)
  return result.structuredContent
}

try {
  const init = {
    protocolVersion: '2025-06-18',
    clientInfo: { name: 'native-check', version: '1' },
    capabilities: {},
  }
  // Corrupt input must not end the session. Check duplicate object keys
  // after unescaping as well as malformed JSON, UTF-8, and NUL escapes.
  child.stdin.write('{\n')
  child.stdin.write(Buffer.from([0xff, 10]))
  child.stdin.write('{"jsonrpc":"2.0","id":1,"\\u0069d":2,"method":"ping"}\n')
  child.stdin.write('{"jsonrpc":"2.0","id":"a\\u0000b","method":"ping"}\n')
  for (let i = 0; i < 4; i++) await reply(null, -32700)
  send(request(0, 'tools/list'), request(1, 'initialize', {}), request(2, 'initialize', init))
  await reply(0, -32002)
  await reply(1, -32602)
  const hello = await reply(2)
  assert.equal(hello.protocolVersion, init.protocolVersion)
  assert(hello.capabilities.tools)
  send(
    request(3, 'tools/list'),
    request(undefined, 'notifications/initialized'),
    request(4, 'initialize', init),
    request(5, 'tools/list'),
    request(5, 'ping'),
    request('5', 'ping'),
    request(6, 'unknown'),
    request(7, 'tools/list', []),
    call(8, 'unknown', {}),
    call(9, 'service_status'),
  )
  await reply(3, -32002)
  await reply(4, -32600)
  const list = await reply(5)
  assert.deepEqual(list, registry)
  assert.equal(new Set(list.tools.map(t => t.name)).size, 8)
  await reply(5, -32600)
  assert.deepEqual(await reply('5'), {})
  await reply(6, -32601)
  await reply(7, -32602)
  await reply(8, -32602)
  const status = await tool(9)
  assert.equal(status.bootstrapConfigured, status.bootstrap.smoke || status.bootstrap.selfHost)
  if (!status.bootstrap.smoke) assert(status.bootstrap.smokeReason)
  if (!status.bootstrap.selfHost) assert(status.bootstrap.selfHostReason)
  assert.equal(status.server.protocolVersion, init.protocolVersion)
  assert.equal(status.server.stale, false)
  assert.equal(status.pipelineBusy, false)
  send(call('bad-profile', 'bootstrap', { profile: 'all' }))
  assert.equal((await tool('bad-profile', true)).execution, 'protocolError')

  const file = 'lmx-dev/libraries/mcp/mcp.lm2'
  const files = ['html/commander-service.ru.md']
  const topic = 'runtime.text_api'
  send(
    call(10, 'get_spec_rule', {}),
    call(11, 'check_file', { file, phase: 'execute' }),
    call(12, 'check_doc_examples', { files: [1] }),
    call(13, 'check_docs_edit', { files, limit: 0.5 }),
    call(14, 'service_status', { extra: 1 }),
  )
  for (let id = 10; id <= 14; id++) {
    assert.equal((await tool(id, true)).execution, 'protocolError')
  }

  // One write makes the cancellation deterministic. Cancel both the running
  // worker and one queued request, then wait for a real worker as a barrier.
  const cancel = requestId => request(undefined, 'notifications/cancelled', { requestId })
  send(
    call(15, 'get_spec_rule', { topic }),
    call(16, 'check_file', { file }),
    request(17, 'ping'),
    call(18, 'service_status'),
    cancel(16), cancel(15),
    call(19, 'get_spec_rule', { topic, max_chars: 80000 }),
    call(20, 'check_file', { file }),
    call(21, 'check_doc_examples', { files }),
  )
  assert.deepEqual(await reply(17), {})
  assert.equal((await tool(18)).pipelineBusy, true)
  const rule = await tool(19)
  assert.equal(rule.status, 'found')
  assert.equal(rule.ruleId, topic)
  assert.match(rule.specRevision, /^[0-9a-f]{64}$/)
  const { file: source, lineStart, lineEnd } = rule.source
  const section = read(source).split('\n').slice(lineStart - 1, lineEnd).join('\n')
  assert.equal(rule.text.trimEnd(), section.trimEnd())
  assert.equal(rule.sectionHash, createHash('sha256').update(rule.text).digest('hex'))
  const syntax = await tool(20)
  assert.equal(syntax.result, 'accepted')
  assert.equal(syntax.executesProgram, false)
  const examples = await tool(21)
  assert.equal(examples.result, 'accepted')
  assert.equal(examples.total, 2)
  assert.equal(examples.results.length, 2)
  for (const row of examples.results) {
    assert.deepEqual(row.errors, [])
    assert.deepEqual(row.unsupported, [])
    assert(row.documentLine > 0)
  }
  send(
    call(22, 'check_file', { file: '../README.md' }),
    call(23, 'check_doc_examples', { files, limit: 1 }),
    call(24, 'get_spec_rule', { topic: '  ' }),
  )
  assert.equal((await tool(22, true)).result, 'notRun')
  const first = await tool(23)
  assert.equal(first.nextOffset, 1)
  assert.deepEqual(first.results, examples.results.slice(0, 1))
  assert.equal((await tool(24, true)).status, 'invalidRequest')

  send(call(25, 'check_docs_edit', { files: [source, ...files], limit: 1 }))
  const report = await tool(25)
  assert.equal(report.result, 'passed')
  assert.equal(report.specRevision, rule.specRevision)
  assert.equal(report.items.length, 1)
  assert.equal(report.continuation.report_id, report.reportId)
  send(
    call(26, 'check_docs_edit', report.continuation),
    call(27, 'check_docs_edit', { report_id: 'not-a-report' }),
  )
  const second = await tool(26)
  assert.equal(second.reportId, report.reportId)
  assert.equal(second.offset, 1)
  assert.notDeepEqual(second.items, report.items)
  assert.equal((await tool(27, true)).result, 'notRun')

  send(request(undefined, 'notifications/progress', {}), request('проверка', 'ping'))
  assert.deepEqual(await reply('проверка'), {})
  send(call(28, 'get_spec_rule', { topic: 'runtime.mcp', max_chars: 8000 }))
  const mcp = await tool(28)
  assert.equal(mcp.ruleId, 'runtime.mcp')
  assert.equal(mcp.text.trimEnd(), read(mcp.source.file).split('\n')
    .slice(mcp.source.lineStart - 1, mcp.source.lineEnd).join('\n').trimEnd())
  assert.equal(mcp.sectionHash, createHash('sha256').update(mcp.text).digest('hex'))
  child.stdin.end()
  assert.equal((await lines.next()).done, true)
  assert.deepEqual(await closed, [0, null])
  console.log('Astra MCP: stdio, cancellation, rules and kernel checks passed with empty PATH')
} finally {
  clearTimeout(timer)
  if (child.exitCode === null) child.kill()
}
