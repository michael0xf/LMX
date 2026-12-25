// Native Astra as an ordinary editor would see it. No executable on PATH.
// node tools/astra_mcp/native/catalogue.mjs /absolute/path/to/lmx [--walk]
import assert from 'node:assert/strict'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { appendFileSync, copyFileSync, mkdirSync, mkdtempSync, realpathSync, rmSync, symlinkSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { createInterface } from 'node:readline'

const binary = realpathSync(process.argv[2])
async function session(root, exercise) {
  const child = spawn(binary, [], {
    cwd: tmpdir(), env: { LMX_MCP_ROOT: root, PATH: '' }, stdio: ['pipe', 'pipe', 'inherit']
  })
  const closed = once(child, 'close')
  const stream = createInterface({input: child.stdout})[Symbol.asyncIterator]()
  const timer = setTimeout(() => child.kill('SIGKILL'), 180000)
  let serial = 0
  async function request(method, params, notify = false) {
    const id = notify ? undefined : ++serial
    child.stdin.write(JSON.stringify({jsonrpc: '2.0', id, method, params}) + '\n')
    if (notify) return
    const reply = JSON.parse((await stream.next()).value)
    assert.equal(reply.id, id)
    assert.equal(reply.error, undefined)
    return reply.result
  }
  try {
    await request('initialize', {
      protocolVersion: '2025-11-25', capabilities: {}, clientInfo: {name: 'catalogue', version: '1'}
    })
    await request('notifications/initialized', {}, true)
    await exercise(async (name, args, expected = 'passed') => {
      const answer = await request('tools/call', {name, arguments: args})
      const data = answer.structuredContent
      assert.equal(data.result, expected, name + ' ' + JSON.stringify(data).slice(0, 400))
      return data
    })
  } finally {
    child.stdin.end()
    const [code] = await closed
    clearTimeout(timer)
    assert.equal(code, 0)
  }
}

const file = 'docs/runtime_server/src/text_api.lmx'
const registry = 'tools/astra_mcp/native/tools.json'
const scratch = mkdtempSync(join(tmpdir(), 'astra-catalogue-'))
const count = {sql: 'SELECT count(*) AS n FROM node'}
try {
  mkdirSync(join(scratch, 'tools/astra_mcp/native'), {recursive: true})
  copyFileSync(registry, join(scratch, registry))
  mkdirSync(join(scratch, 'src'))
  const local = 'src/test.lmx'
  copyFileSync(file, join(scratch, local))
  await session(scratch, async run => {
    await run('query_catalogue', count, 'notRun')
    await run('bootstrap', {}, 'notRun')
    const build = await run('catalogue_build', {scope: ['src', local]})
    assert.equal(build.refusedCount, 0)
    assert.equal(build.files, 1)
    const size = (await run('query_catalogue', count)).items[0].n
    assert(size > 0)
    const named = await run('query_catalogue', {
      query: 'definition', parameters: {name: 'LmxTextEndpoint'}
    })
    assert.equal(named.items[0].file, local)
    assert.deepEqual(named.items[0].path, ['LmxTextEndpoint'])
    const forms = {query: 'forms', parameters: {head: 'return'}, limit: 1}
    const first = await run('query_catalogue', forms)
    assert.equal(first.nextOffset, 1)
    const second = await run('query_catalogue', {...forms, offset: first.nextOffset})
    assert.notDeepEqual(second.items[0].places, first.items[0].places)
    for (const sql of ['SELECT 1; SELECT 2', 'PRAGMA user_version', 'DELETE FROM file']) {
      await run('query_catalogue', {sql}, 'notRun')
    }
    await run('catalogue_build', {scope: ['src', '../test.lmx']}, 'notRun')
    symlinkSync(realpathSync(file), join(scratch, 'src/alias.lmx'))
    await run('catalogue_build', {scope: 'src'}, 'notRun')
    assert.equal((await run('query_catalogue', count)).items[0].n, size)
    appendFileSync(join(scratch, local), '\n')
    assert.equal((await run('query_catalogue', count)).staleFiles, 1)
    await run('catalogue_build', {scope: local})
    assert.equal((await run('query_catalogue', count)).stale, false)
  })
  await session(scratch, async run => { await run('query_catalogue', count, 'notRun') })
} finally {
  rmSync(scratch, {recursive: true, force: true})
}
console.log('Astra catalogue OK: private sessions, syntax, pagination, read-only SQL, rollback and freshness')
if (process.argv.includes('--walk')) {
  await session(realpathSync('.'), async run => {
    await run('catalogue_build', {scope: [file], phase: 'static'})
    const counts = {}
    for (const table of ['method', 'call', 'signature', 'outside_call', 'walk_recipe']) {
      const answer = await run('query_catalogue', {sql: 'SELECT count(*) AS n FROM ' + table})
      counts[table] = answer.items[0].n
      assert(counts[table] > 0, table)
    }
    const query = {query: 'callees', parameters: {name: 'read'}, limit: 2}
    await run('query_catalogue', {...query, tree_root: 'src'}, 'notRun')
    const calls = await run('query_catalogue', query)
    assert.equal(calls.items.length, 2)
    assert(calls.items.every(item => item.callee && item.sites > 0))
    console.log('Astra static walk OK', counts)
  })
}
