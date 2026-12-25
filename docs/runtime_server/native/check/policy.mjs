// Exercise the same binary twice, with no external interpreter on PATH.
// Change only the trusted L3 file in a private deployment, never the build.
import assert from 'node:assert/strict'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import {copyFileSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {resolve} from 'node:path'
import {createInterface} from 'node:readline'

assert.equal(process.argv.length, 3, 'policy.mjs BUILD_DIRECTORY')
const from = resolve(process.argv[2])
const cwd = mkdtempSync(resolve(tmpdir(), 'lmx-owner-'))
const env = {...process.env, PATH: ''}
for (const key of Object.keys(env)) if (/^LMX_(AI|MCP)_/.test(key)) delete env[key]

async function run(expected) {
    const app = spawn('./product/lmx', [], {cwd, env, stdio: ['ignore', 'pipe', 'inherit']})
    const exited = once(app, 'close')
    const timer = setTimeout(() => app.kill('SIGKILL'), 20000)
    const lines = createInterface({input: app.stdout})[Symbol.asyncIterator]()
    try {
        assert.match((await lines.next()).value, /F5/)
        const port = Number((await lines.next()).value)
        const url = (await lines.next()).value
        assert.equal(url, 'http://127.0.0.1:' + port + '/agent')
        const send = async (id, command, status) => {
            const response = await fetch(url, {
                method: 'POST', headers: {'Content-Type': 'application/lmx'},
                body: 'message:\n    id: "' + id + '"\n    expression:\n        ' + command + '\n'
            })
            const text = await response.text()
            assert.equal(response.status, status, text.slice(0, 140))
            assert(text.includes('correlation: "' + id + '"'))
            return text
        }
        const choice = 'select:\n            key: "view"'
        const call = 'invoke:\n            method: "tools/call"\n            params:\n' +
                     '                name: "select"\n                arguments:\n                    key: "view"'
        for (const [id, command] of [['direct', choice], ['invoke', call]]) {
            const reply = await send(id, command, expected)
            assert(reply.includes(expected === 200 ? 'key: "view"' : 'denied'))
        }
        const panel = await fetch(url + '/graph?root=panel')
        assert.equal(panel.status, 200)
        assert((await panel.text()).includes(expected === 200 ? 'focus :int 0' : 'focus :int 1'))
        assert((await send('list', 'invoke:\n            method: "tools/list"', 200)).includes('select'))
        const finished = await fetch(new URL('/finish', url), {method: 'POST', body: ''})
        assert.equal(finished.status, 200)
        await finished.text()
        assert.deepEqual(await exited, [0, null])
    } finally {
        clearTimeout(timer)
        if (app.exitCode == null && !app.signalCode) app.kill()
    }
}

try {
    mkdirSync(resolve(cwd, 'product'))
    for (const file of ['product/lmx', 'product/lmx.lmx', 'keys.lmx', 'keys.sqlite', 'build.sqlite',
                        'endpoint.md', 'session.md', 'text_api.lmx']) {
        copyFileSync(resolve(from, file), resolve(cwd, file))
    }
    await run(200)
    const path = resolve(cwd, 'text_api.lmx')
    const initial = readFileSync(path, 'utf8')
    const gate = '        if: granted != 1'
    assert.equal(initial.split(gate).length, 2)
    writeFileSync(path, initial.replace(gate, '        if: operation = 2\n            return: -1\n' + gate))
    await run(403)
    console.log('L3 OK: one binary, no PATH, direct and tools/call obey the changed owner policy')
} finally {
    rmSync(cwd, {force: true, recursive: true})
}
