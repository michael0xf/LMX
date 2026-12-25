// Controlled stdio peer for session.mjs. All resources and roots are fictional.
import assert from 'node:assert/strict'
import {randomUUID} from 'node:crypto'
import {createInterface} from 'node:readline'

assert.equal('LMX_MCP_TOKEN' in process.env, false, 'HTTP credential leaked to the provider')
assert.equal('LMX_MCP_ARGV' in process.env, false, 'MCP launch options leaked to the provider')
let toolName = 'echo_' + randomUUID()
const cursor = randomUUID()
const reverseId = 'roots-' + randomUUID()
const schema = {type: 'object'}
let initialized = false
let rootsCaller, slowCaller, cancellation

function send(fields) {
    process.stdout.write(JSON.stringify({jsonrpc: '2.0', ...fields}) + '\n')
}
function answer(id, object) {
    send({id, result: {content: [{type: 'text', text: 'ok'}], structuredContent: object}})
}

for await (const line of createInterface({input: process.stdin})) {
    const {jsonrpc, id, method, params, result} = JSON.parse(line)
    assert.equal(jsonrpc, '2.0')
    if (method === 'initialize') {
        assert.deepEqual(params.capabilities.roots, {})
        send({id, result: {
            protocolVersion: params.protocolVersion,
            capabilities: {tools: {listChanged: true}, resources: {}},
            serverInfo: {name: 'session-check', version: '1'}
        }})
        continue
    }
    if (method === 'notifications/initialized') {
        assert.equal(id, undefined)
        initialized = true
        continue
    }
    assert(initialized)
    if (method === 'tools/list') {
        if (!params.cursor) {
            // Deliberately shadows a local alias, never the direct LMX command.
            send({id, result: {tools: [{name: 'current', inputSchema: schema}], nextCursor: cursor}})
        } else {
            assert.equal(params.cursor, cursor)
            send({id, result: {tools: [{name: toolName, inputSchema: schema}]}})
        }
    } else if (method === 'tools/call') {
        if (params.name === 'current') {
            answer(id, {source: 'provider'})
            continue
        }
        assert.equal(params.name, toolName)
        const data = params.arguments
        if (data.mode === 'roots') {
            rootsCaller = id
            send({method: 'notifications/progress', params: {
                progressToken: params._meta.progressToken, progress: 1, total: 2
            }})
            send({id: reverseId, method: 'roots/list', params: {}})
        } else if (data.mode === 'disconnect') {
            process.exit(0)
        } else if (data.mode === 'wait') {
            slowCaller = id
        } else {
            answer(id, data)
        }
    } else if (method === undefined) {
        assert.equal(id, reverseId)
        assert(rootsCaller)
        answer(rootsCaller, {roots: result.roots, replyId: id})
        rootsCaller = undefined
    } else if (method === 'notifications/cancelled') {
        assert.equal(id, undefined)
        assert(slowCaller)
        assert.equal(params.requestId, slowCaller)
        cancellation = params.reason
    } else if (method === 'resources/read') {
        // Synchronization point. Deliver the late answer ahead of this request's
        // own reply, without depending on the host's thread scheduling.
        if (cancellation) {
            answer(slowCaller, {reason: cancellation, completed: true})
            slowCaller = cancellation = undefined
            toolName = 'echo_' + randomUUID()
            send({method: 'notifications/tools/list_changed', params: {}})
        }
        send({id, result: {contents: [{uri: params.uri, text: 'Текст ресурса'}]}})
    } else {
        send({id, error: {code: -32601, message: 'Unknown provider method'}})
    }
}
