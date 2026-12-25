// Linux: exercise explicit IPv4 binding without exposing a socket to the LAN.
// Run with node docs/runtime_server/native/check/network.mjs BUILD_DIRECTORY.
import assert from 'node:assert/strict'
import {spawn, spawnSync} from 'node:child_process'
import {randomBytes} from 'node:crypto'
import {once} from 'node:events'
import {request} from 'node:http'
import {createServer} from 'node:net'
import {resolve} from 'node:path'
import {createInterface} from 'node:readline'

assert.equal(process.platform, 'linux', 'requires the Linux loopback alias 127.0.0.2')
assert.equal(process.argv.length, 3, 'network.mjs BUILD_DIRECTORY')
const cwd = resolve(process.argv[2])
const host = '127.0.0.2'
const token = randomBytes(24).toString('hex')
const base = {...process.env}
for (const key of Object.keys(base)) if (/^LMX_(AI|MCP)_/.test(key)) delete base[key]
base.LMX_AI_BIND = host

function refuse(options, status) {
    const test = spawnSync('./product/lmx', [], {
        cwd, env: {...base, ...options}, encoding: 'utf8', timeout: 15000, killSignal: 'SIGKILL'
    })
    assert.equal(test.status, status, 'startup should refuse ' + Object.keys(options).join(', '))
    assert(!test.stdout.includes('/agent'), 'refused startup printed an endpoint')
    assert(!test.stdout.includes(token) && !test.stderr.includes(token))
}

refuse({}, 9)
refuse({LMX_AI_TOKEN: 'short'}, 9)
refuse({LMX_AI_TOKEN: token + ' invalid'}, 9)
refuse({LMX_AI_TOKEN: token, LMX_AI_BIND: '127.0.0.999'}, 6)
refuse({LMX_AI_TOKEN: token, LMX_AI_PORT: '65536'}, 6)
refuse({LMX_AI_TOKEN: token, LMX_AI_PORT: '12x'}, 6)
console.log('Startup OK: rejected missing or invalid credentials, address and port')

// Keep the same port occupied on 127.0.0.1. An accidental bind to that
// address or to all interfaces cannot satisfy the positive case.
const guard = createServer(socket => socket.destroy())
guard.listen(0, '127.0.0.1')
await once(guard, 'listening')
const port = guard.address().port
const env = {...base, LMX_AI_PORT: String(port), LMX_AI_TOKEN: token}
const app = spawn('./product/lmx', [], {cwd, env, stdio: ['ignore', 'pipe', 'inherit']})
const exited = once(app, 'close')
const deadline = setTimeout(() => app.kill('SIGKILL'), 30000)
const lines = createInterface({input: app.stdout})[Symbol.asyncIterator]()
const bearer = 'Bearer ' + token
const allowed = {Authorization: bearer}

async function exchange(path, status, auth = {}, body) {
    const headers = {...auth}
    if (body !== undefined) {
        headers['Content-Type'] = 'application/lmx'
        headers['Content-Length'] = Buffer.byteLength(body)
    }
    const response = await new Promise((accept, reject) => {
        const req = request({hostname: host, localAddress: '127.0.0.1', port, path, agent: false,
            headers, method: body === undefined ? 'GET' : 'POST'}, accept)
        req.on('error', reject)
        req.setTimeout(5000, () => req.destroy(Error('loopback request timed out')))
        req.end(body)
    })
    const chunks = []
    for await (const chunk of response) chunks.push(chunk)
    const bytes = Buffer.concat(chunks)
    assert.equal(response.statusCode, status, path)
    assert.equal(response.headers['cache-control'], 'no-store')
    assert(!bytes.includes(token))
    if (status === 403) assert.equal(bytes.toString(), 'Access denied')
    return bytes
}

try {
    assert.match((await lines.next()).value, /F5/)
    assert.equal((await lines.next()).value, String(port))
    assert.equal((await lines.next()).value, 'http://' + host + ':' + port + '/agent')
    for (const path of ['/agent', '/agent/graph?root=panel', '/agent/catalogue', '/agent/build', '/help/view']) {
        await exchange(path, 403)
    }
    const wrong = bearer.slice(0, -1) + (bearer.endsWith('a') ? 'b' : 'a')
    await exchange('/agent', 403, {Authorization: wrong})
    await exchange('/agent', 403, {Authorization: [bearer, bearer]})
    await exchange('/agent', 403, {...allowed, Origin: 'null'})
    await exchange('/agent', 403, {...allowed, 'Sec-Fetch-Site': 'same-origin'})
    await exchange('/finish', 403, {}, '')
    const select = 'message:\n    id: "choose"\n    expression:\n        select:\n            key: "view"\n'
    await exchange('/agent', 403, {Authorization: wrong}, select)
    assert((await exchange('/agent', 200, allowed)).includes('tools/list'))
    const panel = async () => (await exchange('/agent/graph?root=panel', 200, allowed)).toString()
    assert.match(await panel(), /focus :int 1/)
    await exchange('/agent', 200, allowed, select)
    assert.match(await panel(), /focus :int 0/)
    await exchange('/finish', 200, allowed, '')
    assert.deepEqual(await exited, [0, null])
    console.log('Loopback OK: separate address, explicit port, bearer checks, live panel and shutdown')
} finally {
    clearTimeout(deadline)
    if (app.exitCode == null && !app.signalCode) app.kill()
    guard.close()
}
