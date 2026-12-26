// Run with node docs/runtime_server/native/check/startup.mjs BUILD_DIRECTORY.
import assert from 'node:assert/strict'
import {spawn} from 'node:child_process'
import {randomBytes} from 'node:crypto'
import {once} from 'node:events'
import {writeSync} from 'node:fs'
import {resolve} from 'node:path'
import {createInterface} from 'node:readline'
import {setTimeout as delay} from 'node:timers/promises'
import {fileURLToPath} from 'node:url'

// The third peer takes longer than the old limit, then leaves tools/list unanswered.
async function provider(mode) {
    for await (const line of createInterface({input: process.stdin})) {
        const {method, id, params} = JSON.parse(line)
        if (method === 'initialize') {
            writeSync(2, 'received initialize\n')
            if (mode === 'exit') process.exit(37)
            if (mode === 'silent') continue
            await delay(11000)
            const result = {protocolVersion: params.protocolVersion, capabilities: {tools: {}}}
            console.log(JSON.stringify({jsonrpc: '2.0', id, result}))
        } else if (method === 'tools/list') {
            writeSync(2, 'received tools/list\n')
        }
    }
}

async function check(mode, diagnostic) {
    const env = {...process.env, PATH: ''}
    for (const key of Object.keys(env)) if (/^LMX_MCP_/.test(key)) delete env[key]
    env.LMX_MCP_TOKEN = randomBytes(24).toString('hex')
    env.LMX_MCP_ARGV = JSON.stringify([process.execPath, fileURLToPath(import.meta.url), '--peer', mode])
    const cwd = resolve(process.argv[2])
    const start = performance.now()
    const app = spawn('./product/lmx', [], {cwd, env, stdio: ['ignore', 'ignore', 'pipe']})
    const deadline = setTimeout(() => app.kill('SIGKILL'), 90000)
    let log = ''
    let received
    app.stderr.setEncoding('utf8').on('data', chunk => {
        log += chunk
        if (received == null && log.includes('received initialize')) received = performance.now()
    })
    try {
        assert.deepEqual(await once(app, 'close'), [8, null], log)
        assert.match(log, /received initialize/)
        assert.match(log, diagnostic)
        // Allow startup on a busy host. The actual wait is bounded by the
        // time from provider receipt below and by the time from launch above.
        const end = performance.now()
        if (mode === 'exit') {
            assert.doesNotMatch(log, /timed out/)
            assert(end - received < 5000, 'waited after provider exit')
        } else if (mode === 'silent') {
            assert(end - start >= 59000 && end - received < 70000, 'initialize deadline')
        } else {
            assert.match(log, /received tools\/list/)
            assert(end - start >= 20000 && end - received < 31000, 'tools/list deadline')
        }
        console.log('Startup OK', mode, Math.round(end - received), 'ms since initialize')
    } finally {
        clearTimeout(deadline)
    }
}

if (process.argv[2] === '--peer') {
    await provider(process.argv[3])
} else {
    assert.equal(process.argv.length, 3, 'startup.mjs BUILD_DIRECTORY')
    await check('exit', /exit code 37/)
    await check('silent', /timed out waiting for initialize/)
    await check('slow', /timed out waiting for tools\/list/)
}
