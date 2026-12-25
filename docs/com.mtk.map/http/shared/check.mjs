// External client only. Each service, including each editor, is a separate
// copy of the LMX application. No test reads the directory or a document DB.
// node check.mjs /absolute/path/to/product/lmx [COMMANDER_BUILD]
import assert from 'node:assert/strict'
import {spawn} from 'node:child_process'
import {randomBytes} from 'node:crypto'
import {once} from 'node:events'
import {mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync} from 'node:fs'
import {request} from 'node:http'
import {tmpdir} from 'node:os'
import {dirname, join} from 'node:path'
import {createInterface} from 'node:readline'

const binary = realpathSync(process.argv[2])
const home = mkdtempSync(join(tmpdir(), 'lmx-mix-'))
const running = new Set()
let serial = 0

async function bounded(task, message) {
    let timer
    try {
        return await Promise.race([task, new Promise((_, reject) => {
            timer = setTimeout(() => reject(new Error(message)), 30000)
        })])
    } finally {
        clearTimeout(timer)
    }
}

async function start(name, parent, node) {
    const token = randomBytes(24).toString('hex')
    const env = {PATH: '', LMX_WWM_HOME: home, LMX_WWM_SERVICE: name, LMX_WWM_TOKEN: token}
    if (parent) env.LMX_WWM_PARENT = parent
    if (node) env.LMX_WWM_NODE = node
    const child = spawn(binary, [], {cwd: dirname(binary), env, stdio: ['ignore', 'pipe', 'inherit']})
    const service = {name, token, child, exited: once(child, 'close')}
    running.add(service)
    const lines = createInterface({input: child.stdout})
    const first = await bounded(lines[Symbol.asyncIterator]().next(), name + ' startup timeout')
    assert(!first.done, name + ' closed before announcing a port')
    service.port = Number(first.value)
    assert(Number.isInteger(service.port) && service.port > 0 && service.port < 65536, name + ' invalid port')
    const description = await exchange(service, '/wwm')
    assert.match(description, /wwm/i)
    assert(!description.includes(token))
    return service
}

async function exchange(service, path, body, token = service.token, expected = 200) {
    const headers = {Authorization: 'Bearer ' + token}
    if (body != null) {
        headers['Content-Length'] = Buffer.byteLength(body)
        headers['Content-Type'] = 'application/lmx'
    }
    const response = await new Promise((resolve, reject) => {
        const req = request({host: '127.0.0.1', port: service.port, path, headers, agent: false,
            method: body == null ? 'GET' : 'POST', signal: AbortSignal.timeout(15000)}, resolve)
        req.on('error', reject)
        req.end(body)
    })
    const chunks = []
    for await (const chunk of response) chunks.push(chunk)
    const text = Buffer.concat(chunks).toString('utf8')
    const details = service.name + ' ' + path + ': ' + response.statusCode + ' ' + text.slice(0, 240)
    if (token !== service.token) assert([401, 403].includes(response.statusCode), details)
    else assert.equal(response.statusCode, expected, details)
    return text
}

// The two HTTP servers use the same decoder but share no credentials,
// methods, or receipts. Run before the first allocation in board.
async function checkAccess(board, cwd) {
    const token = randomBytes(24).toString('hex')
    const child = spawn('./product/lmx', [], {cwd: realpathSync(cwd), env: {PATH: '', LMX_MCP_TOKEN: token},
        stdio: ['ignore', 'pipe', 'inherit']})
    const app = {name: 'Commander', token, child, exited: once(child, 'close')}
    running.add(app)
    const lines = createInterface({input: child.stdout})[Symbol.asyncIterator]()
    const line = async () => (await bounded(lines.next(), 'Commander startup timeout')).value
    assert.match(await line(), /F5/)
    app.port = Number(await line())
    assert.equal(await line(), 'http://127.0.0.1:' + app.port + '/mcp')
    const header = 'message:\n    id: "same-id"\n    expression:\n        '
    const edit = header + 'wwm:\n            op: "create"\n            cells: ["private"]\n'
    const select = header + 'select:\n            key: "view"\n'
    const panel = () => exchange(app, '/mcp/graph?root=panel')
    assert.match(await panel(), /focus :int 1/)
    await exchange(app, '/mcp', select, board.token)
    await exchange(board, '/wwm', edit, app.token)
    // An executable document belongs on the trusted local input only.
    const doc = 'readback:\n    run:\n        door.tell(1)\nend: readback\n'
    await exchange(board, '/wwm', doc, board.token, 400)
    await exchange(app, '/mcp', doc, app.token, 400)
    await exchange(board, '/wwm', select, board.token, 422)
    await exchange(app, '/mcp', edit, app.token, 422)
    assert.match(await panel(), /focus :int 1/)
    // The owner keeps even a negative receipt. It is local to this
    // session. Another application may use that id for a valid request.
    assert.match(await exchange(app, '/mcp', select, app.token, 409), /idConflict/)
    expect(await call(board, {op: 'node'}, 'same-id'), {base: '3.17.4'})
    assert.match(await panel(), /focus :int 1/)
    await exchange(app, '/mcp', select.replace('same-id', 'accepted'))
    assert.match(await panel(), /focus :int 0/)
    await stop(app)
    console.log('door: independent credentials and operations on /mcp and /wwm OK')
}

async function stop(service) {
    await exchange(service, '/finish', '')
    assert.deepEqual(await bounded(service.exited, service.name + ' shutdown timeout'), [0, null])
    running.delete(service)
}

async function call(service, args, id = 'mix-' + ++serial) {
    const literal = JSON.stringify(JSON.stringify(args)).replaceAll('{', '\\173')
    const message = 'message:\n    id: "' + id + '"\n    expression:\n        wwm:\n' +
        '            paramsJson: ' + literal + '\n'
    return packet(service, message, id)
}

async function packet(service, message, id) {
    const text = await exchange(service, '/wwm', message)
    assert(text.includes('correlation: "' + id + '"'), service.name + ': ' + text.slice(0, 240))
    assert.match(text, /^\s*result:/m)
    const match = text.match(/^\s*json:\s*(".*")\s*$/m)
    assert(match, 'No result.json for ' + id)
    // Decode LMX octal escapes without losing escaped backslashes in cell text.
    const quoted = match[1].replace(/\\\\|\\([0-7]{3})/g, (token, octal) =>
        octal ? '\\u' + parseInt(octal, 8).toString(16).padStart(4, '0') : token)
    return JSON.parse(JSON.parse(quoted))
}

function expect(reply, fields) {
    const expected = {...fields, ok: !fields.error}
    for (const key of Object.keys(expected))
        assert.deepEqual(reply[key], expected[key], key + ' in ' + JSON.stringify(reply).slice(0, 360))
    if (fields.error) assert(!('cells' in reply))
    return reply
}

try {
    const root = await start('root', null, '3.17')
    let board = await start('board', 'root', '4')
    if (process.argv[3]) await checkAccess(board, process.argv[3])
    const anna = await start('anna', 'board')
    const ben = await start('ben')
    let leaf = await start('leaf', 'root')
    await exchange(anna, '/wwm', null, ben.token)
    expect(await call(board, {op: 'node'}), {base: '3.17.4', owner: 'board', service: 'board', node: true})
    expect(await call(anna, {op: 'node'}), {base: '3.17.4', owner: 'board', node: false})
    expect(await call(leaf, {op: 'node'}), {base: '3.17', owner: 'root', node: false})

    // The owner creates a custom document. The two editors know only their
    // own local endpoints and the path returned by create.
    const title = {kind: 'heading', text: 'Планы {май}', tags: ['Микс', 'A\\173']}
    const cells = [title, {kind: 'task', text: 'Read', done: false}]
    const created = expect(await call(board, {op: 'create', cells}, 'new-board'),
        {path: '3.17.4.1', revision: 0, cells})
    const path = created.path
    assert.deepEqual(await call(board, {op: 'create', cells}, 'new-board'), created)
    const left = expect(await call(anna, {op: 'open', path, position: 1, bias: 'left'}),
        {position: 1, revision: 0, cells})
    const right = expect(await call(ben, {op: 'open', path: '003.017.004.01', position: 1}),
        {position: 1, revision: 0, cells})
    assert(left.cursor && right.cursor && left.cursor !== right.cursor)
    expect(await call(ben, {op: 'move', path, cursor: left.cursor, position: 0}), {error: 'unknownCursor'})
    const insert = {op: 'edit', path, cursor: left.cursor, baseRevision: 0, remove: 0, cells: ['Тема']}
    const first = [title, 'Тема', cells[1]]
    const accepted = expect(await call(anna, insert, 'edit-a'), {position: 1, revision: 1, cells: first})
    assert.deepEqual(await call(anna, insert, 'edit-a'), accepted)
    expect(await call(anna, {...insert, cells: ['Другая тема']}, 'edit-a'), {error: 'idConflict'})

    // The other cursor moved with its cell. A stale writer reads its new
    // position and retries with a fresh request id and current revision.
    const change = {op: 'edit', path, cursor: right.cursor, baseRevision: 0, remove: 1,
        cells: [{...cells[1], done: true}]}
    expect(await call(ben, change), {error: 'staleRevision', revision: 1})
    expect(await call(ben, {op: 'snapshot', path, cursor: right.cursor}), {position: 2, revision: 1, cells: first})
    const second = [title, 'Тема', change.cells[0]]
    expect(await call(ben, {...change, baseRevision: 1}), {position: 3, revision: 2, cells: second})
    expect(await call(anna, {op: 'move', path, cursor: left.cursor, position: 2}), {position: 2, revision: 2})
    expect(await call(board, {op: 'snapshot', path}), {revision: 2, cells: second})
    assert.deepEqual(await call(anna, insert, 'edit-a'), accepted)
    console.log('Mix HTTP: common document, cursor ownership, bias, conflict, stale revision and replay OK')

    // The default owner allocates a document for a service that has no node.
    const local = expect(await call(leaf, {op: 'create', cells: [null, 7]}, 'local'), {revision: 0, cells: [null, 7]})
    assert.match(local.path, /^3\.17\.\d+$/)
    assert.notEqual(local.path, '3.17.4')
    expect(await call(root, {op: 'snapshot', path: local.path}), {cells: [null, 7]})
    expect(await call(ben, {op: 'snapshot', path: '3.170.1'}), {error: 'noRoute'})
    expect(await call(ben, {op: 'snapshot', path: '3..17'}), {error: 'badPath'})

    // An editor can copy the actual example that a GET describes.
    const help = await exchange(anna, '/wwm')
    const example = help.match(/^message:\n[\s\S]*?(?=\n\n)/m)[0] + '\n'
    const exampleReply = await exchange(anna, '/wwm', example)
    assert.match(exampleReply, /correlation: "new"/)
    assert.match(exampleReply, /Hello/)
    assert.match(exampleReply, /Mix/)

    // Two real clients submit writes based on the same revision. Which
    // one wins is immaterial, but the two must not both succeed.
    const race = await call(root, {op: 'create', cells: []})
    const edits = await Promise.all([anna, ben].map(editor => call(editor,
        {op: 'open', path: race.path})))
    const writers = await Promise.all([anna, ben].map((editor,i) => call(editor,
        {op: 'edit', path: race.path, cursor: edits[i].cursor,
         baseRevision: 0, remove: 0, cells: [editor.name]})))
    assert.equal(writers.filter(x => x.ok).length, 1)
    expect(writers.find(x => !x.ok), {error: 'staleRevision', revision: 1})
    expect(await call(root, {op: 'snapshot', path: race.path}),
        {revision: 1, cells: writers.find(x => x.ok).cells})
    console.log('Mix HTTP: published LMX example and two simultaneous writers OK')

    // The auto node and the first document occupy different child slots.
    const branch = await start('branch', 'board', 'auto')
    const child = expect(await call(branch, {op: 'node'}), {node: true, owner: 'branch'})
    assert.match(child.base, /^3\.17\.4\.\d+$/)
    assert.notEqual(child.base, path)
    const nested = expect(await call(branch, {op: 'create', cells: ['child']}), {revision: 0})
    assert(nested.path.startsWith(child.base + '.'))

    // Any running service can now hold its own branch. A previous create
    // still replays at its original owner. No service is relaunched here.
    const separate = expect(await call(leaf, {op: 'branch'}), {node: true, owner: 'leaf'})
    assert(!separate.base.startsWith('3.17'))
    assert.deepEqual(await call(leaf, {op: 'create', cells: [null, 7]}, 'local'), local)
    const note = expect(await call(leaf, {op: 'create', cells: ['A']}), {revision: 0})
    assert.equal(note.path, separate.base + '.1')
    expect(await call(leaf, {op: 'attach', parent: '3.17.4', slot: '1'}), {error: 'occupied'})
    const attach = {op: 'attach', parent: '003.017.004', slot: '0008'}
    const link = expect(await call(leaf, attach, 'bind'), {path: '3.17.4.8', base: separate.base})
    assert.deepEqual(await call(leaf, attach, 'bind'), link)
    const via = link.path + '.1'
    const held = expect(await call(anna, {op: 'open', path: via, position: 1}), {path: note.path, cells: ['A']})
    expect(await call(anna, {op: 'edit', path: via, cursor: held.cursor, baseRevision: 0, remove: 0, cells: ['B']}),
        {revision: 1, cells: ['A','B']})
    expect(await call(board, {op: 'attach', parent: separate.base}), {error: 'cycle'})
    expect(await call(root, {op: 'attach', parent: child.base}), {error: 'cycle'})
    expect(await call(branch, {op: 'detach', path: link.path}), {error: 'unknownMount'})
    const secondLink = expect(await call(leaf, {op: 'attach', parent: child.base}), {base: separate.base})
    assert(secondLink.path.startsWith(child.base + '.'))
    const unplug = {op: 'detach', path: link.path}
    const detached = expect(await call(leaf, unplug, 'unplug'), {path: link.path})
    assert.deepEqual(await call(leaf, unplug, 'unplug'), detached)
    expect(await call(anna, {op: 'snapshot', path: via}), {error: 'noRoute'})
    expect(await call(anna, {op: 'snapshot', path: note.path, cursor: held.cursor}), {position: 2, cells: ['A','B']})
    expect(await call(anna, {op: 'snapshot', path: secondLink.path + '.1', cursor: held.cursor}), {position: 2})
    console.log('Mix HTTP: live branch, multiple mounts, detach, reservation, cycle and stable cursor OK')
    await stop(board)
    expect(await call(ben, {op: 'snapshot', path}), {error: 'ownerOffline'})
    expect(await call(anna, {op: 'snapshot', path: nested.path}), {cells: ['child']})
    board = await start('board', 'root', '4')
    assert.deepEqual(await call(anna, insert, 'edit-a'), accepted)
    await stop(leaf)
    leaf = await start('leaf', 'root')
    expect(await call(leaf, {op: 'node'}), {base: separate.base, node: true})
    expect(await call(anna, {op: 'snapshot', path: via}), {error: 'noRoute'})
    expect(await call(anna, {op: 'snapshot', path, cursor: left.cursor}), {position: 2, revision: 2, cells: second})
    expect(await call(ben, {op: 'snapshot', path, cursor: right.cursor}), {position: 3, revision: 2, cells: second})

    await stop(root)
    expect(await call(anna, {op: 'snapshot', path: secondLink.path + '.1'}), {cells: ['A','B']})
    expect(await call(branch, {op: 'detach', path: secondLink.path}), {path: secondLink.path})
    expect(await call(anna, {op: 'snapshot', path: secondLink.path + '.1'}), {error: 'noRoute'})
    expect(await call(anna, {op: 'snapshot', path: note.path, cursor: held.cursor}), {position: 2})
    const third = [...second, 'Готово']
    expect(await call(ben, {op: 'edit', path, cursor: right.cursor, baseRevision: 2, remove: 0, cells: ['Готово']}),
        {position: 4, revision: 3, cells: third})
    expect(await call(anna, {op: 'snapshot', path, cursor: left.cursor}), {position: 2, revision: 3, cells: third})
    expect(await call(anna, {op: 'close', path, cursor: left.cursor}), {revision: 3})
    expect(await call(anna, {op: 'snapshot', path, cursor: left.cursor}), {error: 'unknownCursor'})
    expect(await call(leaf, {op: 'snapshot', path: local.path}), {error: 'ownerOffline'})
    for (const service of [branch, anna, ben, leaf, board]) await stop(service)
    console.log('Mix HTTP: default and delegated nodes, independent lifetime, restart and persisted cursors OK')

    // Start an independent service before the first default node.
    rmSync(home, {recursive: true})
    mkdirSync(home, {mode: 0o700})
    const island = await start('island', null, 'independent')
    const islandBase = (await call(island, {op: 'node'})).base
    const hub = await start('hub', null, 'auto')
    const hubBase = (await call(hub, {op: 'node'})).base
    assert(islandBase && hubBase && islandBase !== hubBase)
    const book = await call(island, {op: 'create', cells: ['chapter']})
    const big = '987654321987654321987654321987654321'
    const mounted = expect(await call(island, {op: 'attach', parent: hubBase, slot: big}), {path: hubBase + '.' + big})
    expect(await call(hub, {op: 'snapshot', path: mounted.path + '.1'}), {path: book.path, cells: ['chapter']})
    await stop(hub)
    expect(await call(island, {op: 'detach', path: mounted.path}), {path: mounted.path})
    expect(await call(island, {op: 'snapshot', path: book.path}), {cells: ['chapter']})
    await stop(island)
    console.log('Mix HTTP: independent first service, automatic root and wide address OK')

    // Send the handbook examples unchanged. These use native LMX fields
    // and arrays, independently of the paramsJson tests above.
    rmSync(home, {recursive: true})
    mkdirSync(home, {mode: 0o700})
    const guide = readFileSync(new URL('./README.md', import.meta.url), 'utf8')
    const samples = [...guide.matchAll(/^```lmx\n([\s\S]*?)^```$/gm)].map(match => match[1])
    assert.equal(samples.length, 5)
    const office = await start('office', null, '3.17')
    const tasks = await start('board', 'office', '4')
    const a = await start('anna', 'board')
    const b = await start('boris')
    expect(await packet(tasks, samples[0], 'board-1'), {path: '3.17.4.1', revision: 0})
    expect(await packet(a, samples[1], 'anna-1'), {position: 1, cursor: 'c1'})
    const rightGap = await call(b, {op: 'open', path: '3.17.4.1', position: 1})
    expect(await packet(a, samples[2], 'anna-2'), {position: 1, revision: 1,
        cells: ['Планы', 'На сегодня', 'Прочитать главу']})
    expect(await call(b, {op: 'snapshot', path: '3.17.4.1', cursor: rightGap.cursor}), {position: 2})
    expect(await call(b, {op: 'branch'}), {base: '1'})
    expect(await call(b, {op: 'create', cells: ['лист']}), {path: '1.1'})
    expect(await packet(b, samples[3], 'connect-1'), {path: '3.17.4.8'})
    expect(await call(a, {op: 'snapshot', path: '3.17.4.8.1'}), {cells: ['лист']})
    expect(await packet(b, samples[4], 'disconnect-1'), {path: '3.17.4.8'})
    expect(await call(a, {op: 'snapshot', path: '3.17.4.8.1'}), {error: 'noRoute'})
    for (const service of [office, tasks, a, b]) await stop(service)
    console.log('WWM: all five handbook messages passed verbatim')
} finally {
    for (const service of running) service.child.kill('SIGKILL')
    await Promise.allSettled([...running].map(service => service.exited))
    rmSync(home, {recursive: true, force: true})
}
