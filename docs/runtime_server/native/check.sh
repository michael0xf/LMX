#!/bin/sh
# Integration check, run from the repository root with a built directory.
# Only this external test client uses Node. The application and provider run with an empty PATH.
set -eu
usage() { echo "check.sh BUILD_DIRECTORY [--development | --bootstrap]" >&2; exit 2; }
case "$#:${2-}" in
    1:|2:--development|2:--bootstrap) ;;
    *) usage ;;
esac
[ -x "$1/product/lmx" ] || usage
exec node --input-type=module - "$@" <<'NODE'
import assert from 'node:assert/strict'
import {spawn} from 'node:child_process'
import {createHash, randomBytes} from 'node:crypto'
import {once} from 'node:events'
import {readFileSync} from 'node:fs'
import {request} from 'node:http'
import {resolve} from 'node:path'
import {createInterface} from 'node:readline'

const cwd = resolve(process.argv[2])
const bootstrap = process.argv[3] === '--bootstrap'
const development = bootstrap || process.argv[3] === '--development'
const token = randomBytes(24).toString('hex')
const env = {...process.env}
for (const key of Object.keys(env)) if (/^LMX_(AI|MCP)_/.test(key)) delete env[key]
env.LMX_AI_TOKEN = token
env.LMX_MCP_ROOT = resolve('.')
env.LMX_MCP_ARGV = JSON.stringify([resolve(cwd, 'astra/product/lmx')])
env.PATH = ''
const app = spawn('./product/lmx', [], {cwd, env, stdio: ['ignore', 'pipe', 'inherit']})
const exited = once(app, 'close')
const lines = createInterface({input: app.stdout})[Symbol.asyncIterator]()
const deadline = setTimeout(() => app.kill('SIGKILL'), bootstrap ? 980000 : development ? 360000 : 90000)
let address

async function exchange(path, body, status = 200, auth = token, signal) {
    const response = await new Promise((accept, reject) => {
        const headers = {}
        if (auth) headers.Authorization = 'Bearer ' + auth
        if (body != null) {
            headers['Content-Type'] = 'application/lmx'
            headers['Content-Length'] = Buffer.byteLength(body)
        }
        const req = request(new URL(path, address), {
            method: body == null ? 'GET' : 'POST', headers, agent: false, signal
        }, accept)
        req.on('error', reject)
        req.setTimeout(25000, () => req.destroy(Error('HTTP timeout')))
        req.end(body)
    })
    const chunks = []
    for await (const chunk of response) chunks.push(chunk)
    const bytes = Buffer.concat(chunks)
    const reason = path + ' returned ' + response.statusCode
    if (status === 'denied') assert([401, 403].includes(response.statusCode), reason)
    else assert.equal(response.statusCode, status, reason + ' ' + bytes.toString('utf8', 0, 180))
    return bytes
}

function packet(id, expression) {
    return 'message:\n    id: "' + id + '"\n    expression:\n        ' + expression + '\n'
}
async function post(id, expression) {
    const text = (await exchange('/agent', packet(id, expression))).toString()
    assert(text.includes('correlation: "' + id + '"'), 'missing correlation for ' + id)
    assert(text.includes('result:'), 'no result for ' + id + ' ' + text.slice(0, 240))
    return text
}
function result(text) {
    // The LMX printer escapes opening braces in quoted data as octal \173.
    // Preserve e.g. a literal backslash followed by digits in nested JSON.
    const field = text.match(/^\s*json:\s*(".*")\s*$/m)
    assert(field, 'missing result.json')
    const literal = field[1].replace(/\\\\|\\([0-7]{3})/g, (token, octal) =>
        octal ? '\\u' + parseInt(octal, 8).toString(16).padStart(4, '0') : token)
    return JSON.parse(JSON.parse(literal))
}
async function tool(name, args = '') {
    let call = 'invoke:\n            method: "tools/call"\n            params:\n                name: "' + name + '"'
    if (args) call += '\n                arguments:\n                    ' + args
    const response = result(await post(name, call))
    assert.equal(response.isError, false, name)
    return response.structuredContent
}

// Only an explicit --bootstrap run may submit a build. Use the published
// message verbatim, including the original id on both replays.
async function checkBootstrap(body) {
    assert.match(body, /^    id: "build-seed"$/m)
    assert.match(body, /^            background: true$/m)
    assert.match(body, /^                    profile: "smoke"$/m)
    const rejected = result(await post('invalid-build',
        'invoke:\n            method: "tools/call"\n            params:\n                name: "bootstrap"\n' +
        '                arguments:\n                    profile: "smoke"\n                    command: "/not/a/build-command"'))
    assert.equal(rejected.isError, true)
    assert.equal(rejected.structuredContent.execution, 'protocolError')

    const signal = AbortSignal.timeout(620000)
    const send = async message => result((await exchange('/agent', message, 200, token, signal)).toString())
    const pending = await send(body)
    assert.equal(pending.pending, true)
    assert.equal(pending.requestId, 'build-seed')
    // Poll by replaying one request, without filling the session ledger.
    let reply = await send(body)
    while (reply.pending) {
        assert.deepEqual(reply, pending)
        await new Promise(done => setTimeout(done, 500))
        reply = await send(body)
    }
    assert.equal(reply.isError, false, JSON.stringify(reply).slice(0, 600))
    const data = reply.structuredContent
    assert.equal(data.operation, 'bootstrap')
    assert.equal(data.profile, 'smoke')
    assert.equal(data.execution, 'completed')
    assert.equal(data.result, 'passed')
    assert.equal(data.seedMatched, true)
    assert.equal(data.exitCode, 0)
    const receipt = await send(packet('build-result',
        'invoke:\n            method: "receipt/read"\n            params:\n                requestId: "build-seed"'))
    assert.deepEqual(receipt, reply)
    assert.deepEqual(await send(body), reply)
    console.log('bootstrap smoke passed: command rejected, seed matched, receipt and replay agree')
}

try {
    assert.match((await lines.next()).value, /F5/)
    const port = Number((await lines.next()).value)
    address = (await lines.next()).value
    assert(Number.isInteger(port) && port > 0 && port < 65536)
    assert.equal(address, 'http://127.0.0.1:' + port + '/agent')
    for (const path of ['/agent', '/agent/graph', '/agent/catalogue', '/agent/build']) {
        await exchange(path, null, 'denied', '')
    }
    await exchange('/agent', packet('wrong', 'select:\n            key: "view"'), 'denied', 'wrong')
    await exchange('/finish', '', 'denied', '')
    const description = (await exchange('/agent')).toString()
    assert(!description.includes(token))
    const list = 'invoke:\n            method: "tools/list"'
    const initial = await post('discovery', list)
    const tools = result(initial).tools
    for (const name of ['get_spec_rule', 'check_file', 'bootstrap', 'check_docs_edit',
                        'catalogue_build', 'query_catalogue', 'check_doc_examples', 'service_status']) {
        assert(description.includes(name), 'missing from GET: ' + name)
        assert(tools.some(t => t.name === name && t.inputSchema), 'missing schema: ' + name)
    }
    assert.equal(await post('discovery', list), initial)
    await exchange('/agent', packet('discovery', 'invoke:\n            method: "ping"'), 409)

    const rule = await tool('get_spec_rule', 'topic: "runtime.text_api"\n                    max_chars: 8000')
    assert.equal(rule.status, 'found')
    assert.equal(createHash('sha256').update(rule.text).digest('hex'), rule.sectionHash)
    const service = await tool('service_status')
    assert.equal(service.server.implementation, 'astra-mcp-lmx')
    assert.equal(service.server.stale, false)
    const file = await tool('check_file', 'file: "lmx-dev/libraries/ai/ai.lm2"\n                    phase: "syntax"')
    assert.equal(file.result, 'accepted')
    const samples = await tool('check_doc_examples', 'files: ["html/commander-service.ru.md"]')
    assert.equal(samples.result, 'accepted')
    assert.equal(samples.total, 2)
    const examples = readFileSync('tools/astra_mcp/native/README.md', 'utf8')
    const packets = [...examples.matchAll(/^```lmx\n([\s\S]*?)^```$/gm)].map(m => m[1])
    assert(packets.length >= 2)
    const built = result((await exchange('/agent', packets[0])).toString())
    assert.equal(built.structuredContent.files, 1)
    const found = result((await exchange('/agent', packets[1])).toString())
    assert.equal(found.structuredContent.items[0].name, 'LmxTextEndpoint')
    const background = 'invoke:\n            method: "tools/call"\n            background: true\n' +
        '            params:\n                name: "get_spec_rule"\n                arguments:\n' +
        '                    topic: "runtime.text_api"\n                    max_chars: 8000'
    let job = result(await post('job', background))
    assert.equal(job.pending, true)
    assert.equal(job.requestId, 'job')
    const lookup = 'invoke:\n            method: "receipt/read"\n            params:\n                requestId: "job"'
    for (let i = 0; i < 100 && job.pending; ++i) {
        await new Promise(r => setTimeout(r, 50))
        job = result(await post('poll-' + i, lookup))
    }
    assert.equal(job.isError, false)
    assert.equal(job.structuredContent.sectionHash, rule.sectionHash)
    console.log('MCP OK: discovery, schemas, four calls, background receipt, replay and id conflict')

    const before = await post('first', 'current:')
    assert(before.includes('key: "copy"'))
    assert.match((await exchange('/agent/graph?root=panel')).toString(), /focus :int 1/)
    await post('choose', 'select:\n            key: "view"')
    assert((await post('second', 'current:')).includes('key: "view"'))
    assert.match((await exchange('/agent/graph?root=panel')).toString(), /focus :int 0/)
    assert((await exchange('/agent/graph?key=copy')).includes('F5'))
    assert((await post('lookup', 'catalogue:\n            key: "copy"')).includes('count: 1'))
    for (const [path, db] of [['/agent/catalogue', 'keys.sqlite'], ['/agent/build', 'build.sqlite']]) {
        const bytes = await exchange(path)
        assert(bytes.subarray(0, 16).equals(Buffer.from('SQLite format 3\0')))
        assert(bytes.equals(readFileSync(resolve(cwd, db))), db)
    }
    // The private catalogue and report belong to this connection.
    if (development) {
        for (const [name, args] of [
            ['catalogue_build', 'scope: ["docs/runtime_server/src/text_api.lmx"]'],
            ['query_catalogue', 'sql: "SELECT path FROM file LIMIT 1"'],
            ['check_docs_edit', 'files: ["docs/runtime_server/TEXT_API.md"]\n                    limit: 2']
        ]) {
            const id = 'extra-' + name
            const expression = 'invoke:\n            method: "tools/call"\n            background: true\n' +
                '            params:\n                name: "' + name + '"\n                arguments:\n                    ' + args
            let response = result(await post(id, expression))
            for (let i = 0; i < 360 && response.pending; ++i) {
                await new Promise(done => setTimeout(done, 250))
                response = result(await post('poll-' + name + i, 'invoke:\n            method: "receipt/read"\n' +
                    '            params:\n                requestId: "' + id + '"'))
            }
            assert.equal(response.isError, false, JSON.stringify(response).slice(0, 280))
            const data = response.structuredContent
            assert.equal(data.operation, name)
            assert.equal(data.result, 'passed', name)
            if (name === 'catalogue_build') assert.equal(data.files, 1)
            if (name === 'query_catalogue') assert.equal(data.items[0].path, 'docs/runtime_server/src/text_api.lmx')
            console.log(name, data.result)
        }
    }
    if (bootstrap) {
        assert.equal(packets.length, 3)
        await checkBootstrap(packets[2])
    }
    await exchange('/finish', '')
    assert.deepEqual(await exited, [0, null])
    console.log('Commander OK: access checks, selection, live graph, SQLite and shutdown')
} finally {
    clearTimeout(deadline)
    if (app.exitCode == null && !app.signalCode) app.kill()
}
NODE
