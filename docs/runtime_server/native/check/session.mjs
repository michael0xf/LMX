// Run with node docs/runtime_server/native/check/session.mjs BUILD_DIRECTORY.
import assert from 'node:assert/strict'
import {spawn} from 'node:child_process'
import {randomBytes} from 'node:crypto'
import {once} from 'node:events'
import {request} from 'node:http'
import {resolve} from 'node:path'
import {createInterface} from 'node:readline'
import {setTimeout as delay} from 'node:timers/promises'
import {fileURLToPath} from 'node:url'

assert.equal(process.argv.length, 3, 'session.mjs BUILD_DIRECTORY')
const env = {...process.env}
for (const key of Object.keys(env)) if (/^LMX_(AI|MCP)_/.test(key)) delete env[key]
env.LMX_AI_TOKEN = randomBytes(24).toString('hex')
env.LMX_MCP_ARGV = JSON.stringify([process.execPath, fileURLToPath(new URL('provider.mjs', import.meta.url))])
env.LMX_MCP_CAPABILITIES = JSON.stringify({roots: {}})
const app = spawn('./product/lmx', [], {cwd: resolve(process.argv[2]), env, stdio: ['ignore', 'pipe', 'inherit']})
const lines = createInterface({input: app.stdout})[Symbol.asyncIterator]()
const exited = once(app, 'close')
const deadline = setTimeout(() => app.kill('SIGKILL'), 60000)
let port, sequence = 0

async function http(body, path = '/agent', status = 200) {
    const headers = {Authorization: 'Bearer ' + env.LMX_AI_TOKEN}
    if (body != null) {
        headers['Content-Type'] = 'application/lmx'
        headers['Content-Length'] = Buffer.byteLength(body)
    }
    const reply = await new Promise((resolve, reject) => {
        const req = request({hostname: '127.0.0.1', port, path, headers, agent: false,
            method: body == null ? 'GET' : 'POST'}, resolve)
        req.on('error', reject)
        req.setTimeout(15000, () => req.destroy(Error('HTTP timeout')))
        req.end(body)
    })
    const parts = []
    for await (const part of reply) parts.push(part)
    const text = Buffer.concat(parts).toString()
    assert.equal(reply.statusCode, status, text.slice(0, 240))
    return text
}

async function invoke(method, params = {}, options = {}) {
    const {background = false, id = 'q' + ++sequence, status = 200, failure = false, late = false} = options
    const literal = JSON.stringify(JSON.stringify(params)).replace(/{/g, '\\173')
    const message = 'message:\n    id: "' + id + '"\n    expression:\n        invoke:\n' +
        '            method: "' + method + '"\n            paramsJson: ' + literal + '\n' +
        (background ? '            background: true\n' : '')
    const reply = await http(message, '/agent', status)
    assert(reply.includes('correlation: "' + id + '"'), method)
    if (status !== 200) return reply
    assert(reply.includes(failure ? 'failure:' : 'result:'), reply.slice(0, 240))
    assert.equal(reply.includes('\n            late: true'), late, method)
    const field = reply.match(/^\s*json:\s*(".*")\s*$/m)
    assert(field, method + ' missing JSON')
    const text = field[1].replace(/\\\\|\\([0-7]{3})/g, (token, octal) =>
        octal ? '\\u' + parseInt(octal, 8).toString(16).padStart(4, '0') : token)
    return JSON.parse(JSON.parse(text))
}

try {
    assert.match((await lines.next()).value, /F5/)
    port = Number((await lines.next()).value)
    assert(Number.isInteger(port) && port > 0 && port < 65536)
    assert.equal((await lines.next()).value, 'http://127.0.0.1:' + port + '/agent')
    const description = await http()
    const listing = await invoke('tools/list')
    assert.equal(listing.providerCount, 2)
    const name = listing.tools.find(tool => tool.name.startsWith('echo_'))?.name
    assert(name && description.includes(name), 'second page missing from discovery')
    assert.equal(listing.tools.filter(t => t.name === 'current').length, 1)
    const alias = await invoke('tools/call', {name: 'current'})
    assert.equal(alias.structuredContent.source, 'provider')
    assert.match(await http('message:\n    id: "here"\n    expression:\n        current:\n'), /key: "copy"/)
    const data = {rows: [{code: 'текст {ключ}', value: null}, [false, -3, true], [], {}, '\\173']}
    const echo = await invoke('tools/call', {name, arguments: data})
    assert.deepEqual(echo.structuredContent, data)
    assert.equal((await invoke('test/absent', {}, {failure: true})).code, -32601)
    console.log('Discovery OK: two pages, dynamic tool, alias collision, paramsJson and provider error')

    const task = await invoke('tools/call', {name, arguments: {mode: 'roots'}, _meta: {progressToken: 'next'}},
        {id: 'ask', background: true})
    assert.deepEqual(task, {pending: true, requestId: 'ask'})
    const events = []
    let cursor = 0
    for (let i = 0; i < 80 && events.length < 2; i++) {
        const page = await invoke('events/read', {cursor})
        assert.equal(page.lost, false)
        events.push(...page.events)
        cursor = page.nextCursor
        if (events.length < 2) await delay(25)
    }
    assert.equal(events[0].packet.method, 'notifications/progress')
    assert.equal(events[0].packet.params.progressToken, 'next')
    const input = events[1]
    assert.equal(input.packet.method, 'roots/list')
    assert.equal(input.needsReply, true)
    assert.deepEqual((await invoke('events/read', {cursor})).events, [])
    const roots = [{uri: 'file:///fictional/', name: 'Данные'}]
    const response = {number: input.number, result: {roots}}
    assert.deepEqual(await invoke('client/reply', response), {sent: true})
    await invoke('client/reply', response, {failure: true})
    let answer
    for (let i = 0; i < 80; i++) {
        answer = await invoke('receipt/read', {requestId: 'ask'})
        if (!answer.pending) break
        await delay(25)
    }
    assert.deepEqual(answer.structuredContent, {roots, replyId: input.packet.id})
    console.log('Events OK: progress, cursor, reverse request, unique reply and receipt')

    const slow = await invoke('tools/call', {name, arguments: {mode: 'wait'}}, {id: 'slow', background: true})
    assert.equal(slow.pending, true)
    const reason = 'cancel from test'
    assert.deepEqual(await invoke('notifications/cancelled', {requestId: 'slow', reason}), {sent: true})
    assert.match(await invoke('receipt/read', {requestId: 'slow'}, {status: 409}), /outcomeUnknown/)
    const uri = 'sample://article/title'
    const resource = await invoke('resources/read', {uri})
    assert.deepEqual(resource.contents, [{uri, text: 'Текст ресурса'}])
    const finished = await invoke('receipt/read', {requestId: 'slow'}, {late: true})
    assert.deepEqual(finished.structuredContent, {reason, completed: true})
    console.log('Cancellation OK: unknown outcome, resource read, late result retained')

    const updated = await invoke('tools/list')
    const renamed = updated.tools.find(t => t.name.startsWith('echo_'))?.name
    assert(renamed && renamed !== name && (await http()).includes(renamed))
    await invoke('tools/call', {name, arguments: {}}, {status: 422})
    const refreshed = await invoke('tools/call', {name: renamed, arguments: data})
    assert.deepEqual(refreshed.structuredContent, data)
    console.log('Refresh OK: tools/list_changed replaces the previous provider catalogue')

    // A lost provider must not redirect a previously shadowed command
    // to an unrelated operation on the panel. Direct commands remain valid.
    const gone = await invoke('tools/call', {name: renamed, arguments: {mode: 'disconnect'}},
                              {id: 'lost', status: 409})
    assert.match(gone, /outcomeUnknown/)
    const local = await invoke('tools/list')
    assert.equal(local.providerCount, 0)
    assert(!local.tools.some(row => row.name === 'current' || row.name === renamed))
    assert(!(await http()).includes(renamed))
    await invoke('tools/call', {name: 'current'}, {status: 422})
    assert.match(await http('message:\n    id: "still-here"\n    expression:\n        current:\n'), /key: "copy"/)
    console.log('Disconnect OK: unknown outcome, stale tools removed, no alias substitution')

    await http('', '/finish')
    assert.deepEqual(await exited, [0, null])
} finally {
    clearTimeout(deadline)
    if (app.exitCode == null && !app.signalCode) app.kill()
}
