// External HTTP client only. Each WWM service starts in its own empty directory.
// Linux: node check.mjs /absolute/path/to/product/lmx [COMMANDER_BUILD]
import assert from 'node:assert/strict'
import {spawn} from 'node:child_process'
import {randomBytes} from 'node:crypto'
import {once} from 'node:events'
import {mkdtempSync, readdirSync, readFileSync, realpathSync, rmSync, watch} from 'node:fs'
import {request} from 'node:http'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {createInterface} from 'node:readline'

const binary = realpathSync(process.argv[2])
const running = new Set()
const directories = []
let serial = 0
let address = 1

function key() {
    return randomBytes(24).toString('hex')
}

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

// Only neighbours named at startup can communicate. Each directed link gets
// its own key, distinct from the key used by the operator of either endpoint.
async function start(name, {peers = [], parent, links = parent ? [parent] : []} = {}) {
    const host = '127.0.0.' + ++address
    const cwd = mkdtempSync(join(tmpdir(), 'wwm-' + name + '-'))
    const files = new Set()
    // Check transient files as well as anything left behind at shutdown.
    const watcher = watch(cwd, (_, file) => files.add(file))
    directories.push({cwd, files, watcher})
    const token = key()
    const incoming = new Map(peers.map(peer => [peer, key()]))
    const env = {PATH: '', TMPDIR: cwd, HOME: cwd, LMX_WWM_SERVICE: name, LMX_WWM_TOKEN: token,
        LMX_WWM_BIND: host}
    if (parent) env.LMX_WWM_PARENT = parent.name
    if (peers.length) env.LMX_WWM_PEERS = [...incoming].map(([peer, secret]) => peer + '=' + secret).join(',')
    if (links.length) env.LMX_WWM_LINKS = links.map(target => {
        assert(target.incoming.has(name), target.name + ' has no key for ' + name)
        return target.name + '=' + target.host + ':' + target.port + '/' + target.incoming.get(name)
    }).join(',')
    const child = spawn(binary, [], {cwd, env, stdio: ['ignore', 'pipe', 'inherit']})
    const service = {name, host, token, incoming, child, exited: once(child, 'close')}
    running.add(service)
    const lines = createInterface({input: child.stdout})
    const first = await bounded(lines[Symbol.asyncIterator]().next(), name + ' startup timeout')
    assert(!first.done, name + ' closed before announcing a port')
    service.port = Number(first.value)
    assert(Number.isInteger(service.port) && service.port > 0 && service.port < 65536, name + ' invalid port')
    const description = await exchange(service, '/wwm')
    assert.match(description, /wwm/i)
    for (const secret of [token, ...incoming.values(), ...links.map(target => target.incoming.get(name))])
        assert(!description.includes(secret), name + ' exposed a credential')
    return service
}

async function exchange(service, path, body, token = service.token, expected = 200) {
    const headers = {Authorization: 'Bearer ' + token}
    if (body != null) {
        headers['Content-Length'] = Buffer.byteLength(body)
        headers['Content-Type'] = 'application/lmx'
    }
    const response = await new Promise((resolve, reject) => {
        const req = request({host: service.host, port: service.port, path, headers, agent: false,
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
    const app = {name: 'Commander', host: '127.0.0.1', token, child, exited: once(child, 'close')}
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
    await exchange(app, '/door', null, app.token, 404)
    await exchange(app, '/wwm', null, app.token, 404)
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
    expect(await call(board, {op: 'node'}, 'same-id'), {node: true, owner: 'board'})
    assert.match(await panel(), /focus :int 1/)
    await exchange(app, '/mcp', select.replace('same-id', 'accepted'))
    assert.match(await panel(), /focus :int 0/)
    await stop(app)
    console.log('Separate /mcp and /wwm, internal door, independent credentials and operations OK')
}

async function stop(service) {
    if (service.name === 'Commander') await exchange(service, '/finish', '')
    else expect(await call(service, {op: 'finish'}), {service: service.name})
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

// The first three components are literal indices. At the last level the
// first cell contains text, so the nested document belongs in slot 1.
async function nested(board, anna, boris) {
    expect(await call(board, {op: 'create', cells: []}), {path: '1', revision: 0})
    expect(await call(board, {op: 'create', path: '1', cells: ['title']}), {path: '1.0', revision: 0})
    const path = '1.0.1'
    expect(await call(board, {op: 'create', path: '1.0', cells: ['inside']}), {path, revision: 0})
    const relative = expect(await call(anna, {op: 'open', path: '001.00', position: 0}), {})
    const {cursor} = expect(await call(anna, {op: 'open', from: relative.cursor, path: '1', position: 1}),
        {position: 1, cells: ['inside']})
    // Moving the containing cell changes the path of the child. Its held
    // cursor is still usable before the editor asks for the new address.
    const parent = '1.0'
    const {revision} = expect(await call(board, {op: 'snapshot', path: parent}), {})
    assert(Number.isInteger(revision))
    const other = expect(await call(boris, {op: 'open', path: parent, position: 0}), {position: 0})
    expect(await call(boris, {op: 'edit', cursor: other.cursor, baseRevision: revision,
        remove: 0, cells: ['preface']}), {revision: revision + 1})
    const cells = ['inside', 'changed!']
    expect(await call(anna, {op: 'edit', cursor, baseRevision: 0, remove: 0, cells: ['changed!']}),
        {position: 2, revision: 1, cells})
    expect(await call(anna, {op: 'address', cursor}), {path: '1.0.2'})
    expect(await call(boris, {op: 'snapshot', path: '1.0.2'}), {revision: 1, cells})
    expect(await call(anna, {op: 'snapshot', from: relative.cursor, path: '2'}), {revision: 1, cells})
    expect(await call(board, {op: 'snapshot', path}), {error: 'noRoute'})
    expect(await call(board, {op: 'snapshot', path: '1.0.0'}), {error: 'noRoute'})
    expect(await call(anna, {op: 'snapshot', path: '1..1'}), {error: 'badPath'})
    expect(await call(anna, {op: 'snapshot', path: '1.0.10'}), {error: 'noRoute'})
    console.log('Mix HTTP: nested array indices and a pathless edit after moving the document OK')
}

// Positions at, inside and beyond the interval must track the original
// anchors when a splice removes a whole page and the following insertion
// grows several more pages. The oracle uses ordinary array splices.
async function pages(board, anna, boris) {
    const cells = Array.from({length: 98}, (_, i) => 'x' + i)
    const {path} = expect(await call(board, {op: 'create', cells}), {revision: 0, cells})
    async function open(editor, position, bias) {
        const result = expect(await call(editor, {op: 'open', path, position, bias}), {position, cells})
        assert(result.cursor)
        return result.cursor
    }
    const left = await open(anna, 31, 'left')
    const right = await open(boris, 32, 'right')
    const beyond = await open(boris, 97, 'right')
    const insertion = ['left', 'right']
    cells.splice(31, 37, ...insertion)
    expect(await call(anna, {op: 'edit', cursor: left, baseRevision: 0, remove: 37, cells: insertion}),
        {position: 31, revision: 1, cells})
    expect(await call(boris, {op: 'snapshot', cursor: right}), {position: 33, revision: 1, cells})
    expect(await call(boris, {op: 'snapshot', cursor: beyond}), {position: 62, revision: 1, cells})
    const more = Array.from({length: 48}, (_, i) => 'y' + i)
    cells.splice(33, 0, ...more)
    expect(await call(boris, {op: 'edit', cursor: right, baseRevision: 1, remove: 0, cells: more}),
        {position: 81, revision: 2, cells})
    expect(await call(anna, {op: 'snapshot', cursor: left}), {position: 31, revision: 2, cells})
    expect(await call(boris, {op: 'snapshot', cursor: beyond}), {position: 110, revision: 2, cells})
    expect(await call(board, {op: 'snapshot', path}), {revision: 2, cells})
    console.log('Mix HTTP: cursor anchors across page boundaries, deletion and growth OK')
}

async function competing(board, anna, boris) {
    const {path} = expect(await call(board, {op: 'create', cells: []}), {revision: 0, cells: []})
    const editors = [anna, boris]
    const cursors = await Promise.all(editors.map(editor => call(editor, {op: 'open', path, position: 0})))
    const writers = await Promise.all(editors.map((editor, i) => call(editor,
        {op: 'edit', cursor: cursors[i].cursor, baseRevision: 0, remove: 0, cells: [editor.name]})))
    assert.equal(writers.filter(x => x.ok).length, 1)
    expect(writers.find(x => !x.ok), {error: 'staleRevision', revision: 1})
    const cells = [editors[writers.findIndex(x => x.ok)].name]
    expect(await call(board, {op: 'snapshot', path}), {revision: 1, cells})
    console.log('Mix HTTP: two concurrent writers, one committed revision OK')
}

// A repeatable splice oracle, independent of the port's page layout.
async function stress() {
    const service = await start('stress')
    let seed = 125
    function random(limit) {
        seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0
        return seed % limit
    }
    const cells = Array.from({length: 96}, (_, i) => i)
    const {path} = expect(await call(service, {op: 'create', cells}), {revision: 0})
    let revision = 0
    const handles = []
    for (const position of [0, 16, 31, 32, 48, 64, 80, 96, 33, 47]) {
        const bias = handles.length % 2 ? 'left' : 'right'
        const {cursor} = expect(await call(service, {op: 'open', path, bias, position}), {position})
        handles.push({cursor, bias, position})
    }
    for (let step = 0; step < 220; step++) {
        const active = handles[random(handles.length)]
        async function move(position) {
            expect(await call(service, {op: 'move', cursor: active.cursor, position}), {position})
            active.position = position
        }
        if (step % 3 === 0) await move(random(cells.length + 1))
        let remove = random(Math.min(cells.length - active.position, 72) + 1)
        const insert = Array.from({length: random(36)}, (_, i) => step * 100 + i)
        if (step % 31 === 0) {
            await move(0)
            remove = cells.length
        }
        const at = active.position
        const result = await call(service, {op: 'edit', cursor: active.cursor,
            baseRevision: revision, remove, cells: insert})
        if (remove || insert.length) revision++
        cells.splice(at, remove, ...insert)
        for (const handle of handles) {
            if (handle.position > at) handle.position = Math.max(at, handle.position - remove)
            if (handle.position > at || (handle.position === at && handle.bias === 'right'))
                handle.position += insert.length
        }
        expect(result, {revision, cells, position: active.position})
        for (let j = 0; j < 3; j++) {
            const {cursor, position} = handles[(step + j) % handles.length]
            expect(await call(service, {op: 'snapshot', cursor}), {revision, position})
        }
    }
    await stop(service)
    console.log('Mix HTTP: 220 seeded edits, 660 additional cursor checks OK')
}

try {
    const board = await start('board', {peers: ['anna', 'boris', 'office']})
    await exchange(board, '/door', null, board.token, 404)
    await exchange(board, '/mcp', null, board.token, 404)
    if (process.argv[3]) await checkAccess(board, process.argv[3])
    const anna = await start('anna', {parent: board})
    const boris = await start('boris', {parent: board})
    await exchange(anna, '/wwm', null, boris.token)
    await exchange(board, '/wwm', null, anna.token)
    expect(await call(board, {op: 'node'}), {owner: 'board', service: 'board', node: true})
    expect(await call(anna, {op: 'node'}), {owner: 'board', service: 'anna', node: false})

    // A custom document owned by board. The two independent editor processes
    // have no direct link to one another. An editor cannot use a peer's cursor.
    const title = {kind: 'heading', text: 'Планы {май}', tags: ['Микс', 'A\\173']}
    const cells = [title, {kind: 'task', text: 'Read', done: false}]
    const created = expect(await call(board, {op: 'create', cells}, 'new-board'), {path: '0', revision: 0, cells})
    const path = created.path
    // An empty path is expressed by omitting the field. Root editing uses the same cursor API.
    const rootCursor = expect(await call(board, {op: 'open'}), {position: 0})
    expect(await call(board, {op: 'edit', cursor: rootCursor.cursor, baseRevision: rootCursor.revision,
        remove: 1, cells: []}), {error: 'attached'})
    expect(await call(board, {op: 'close', cursor: rootCursor.cursor}), {position: 0})
    assert.deepEqual(await call(board, {op: 'create', cells}, 'new-board'), created)
    const left = expect(await call(anna, {op: 'open', path, position: 1, bias: 'left'}),
        {position: 1, revision: 0, cells})
    const right = expect(await call(boris, {op: 'open', path: '000', position: 1}),
        {position: 1, revision: 0, cells})
    assert(left.cursor && right.cursor && left.cursor !== right.cursor)
    expect(await call(boris, {op: 'move', cursor: left.cursor, position: 0}), {error: 'unknownCursor'})
    const insert = {op: 'edit', cursor: left.cursor, baseRevision: 0, remove: 0, cells: ['Тема']}
    const first = [title, 'Тема', cells[1]]
    const accepted = expect(await call(anna, insert, 'edit-a'), {position: 1, revision: 1, cells: first})
    assert.deepEqual(await call(anna, insert, 'edit-a'), accepted)
    expect(await call(anna, {...insert, cells: ['Другая тема']}, 'edit-a'), {error: 'idConflict'})

    // The other cursor moved with its cell. A stale writer reads its new
    // position and retries with a fresh request id and current revision.
    const change = {op: 'edit', cursor: right.cursor, baseRevision: 0, remove: 1,
        cells: [{...cells[1], done: true}]}
    expect(await call(boris, change), {error: 'staleRevision', revision: 1})
    expect(await call(boris, {op: 'snapshot', cursor: right.cursor}), {position: 2, revision: 1, cells: first})
    const second = [title, 'Тема', change.cells[0]]
    expect(await call(boris, {...change, baseRevision: 1}), {position: 3, revision: 2, cells: second})
    expect(await call(anna, {op: 'move', cursor: left.cursor, position: 2}), {position: 2, revision: 2})
    expect(await call(board, {op: 'snapshot', path}), {revision: 2, cells: second})
    assert.deepEqual(await call(anna, insert, 'edit-a'), accepted)
    console.log('Mix HTTP: common document, cursor ownership, bias, conflict, stale revision and replay OK')

    await nested(board, anna, boris)
    await pages(board, anna, boris)
    await competing(board, anna, boris)
    // Exercise the actual published message, including native fields.
    const help = await exchange(anna, '/wwm')
    const example = help.match(/^message:\n[\s\S]*?(?=\n\n)/m)[0] + '\n'
    const exampleReply = await exchange(anna, '/wwm', example)
    assert.match(exampleReply, /correlation: "new"/)
    assert.match(exampleReply, /Hello/)
    assert.match(exampleReply, /Mix/)

    const office = await start('office', {links: [board], peers: ['guest']})
    const guest = await start('guest', {parent: office})
    const attach = {op: 'attach', target: 'board'}
    const link = expect(await call(office, attach, 'bind'), {path: '0'})
    assert.deepEqual(await call(office, attach, 'bind'), link)
    expect(await call(office, {...attach, slot: 0}), {error: 'occupied'})
    expect(await call(office, attach), {path: '1'})
    const via = '0.0'
    const held = expect(await call(guest, {op: 'open', path: via, position: 3}), {cells: second, revision: 2})
    const third = [...second, 'Готово']
    expect(await call(guest, {op: 'edit', cursor: held.cursor, baseRevision: 2, remove: 0,
        cells: ['Готово']}), {position: 4, revision: 3, cells: third})
    expect(await call(anna, {op: 'snapshot', cursor: left.cursor}), {position: 2, revision: 3, cells: third})
    expect(await call(boris, {op: 'snapshot', cursor: right.cursor}), {position: 4, revision: 3, cells: third})
    const unplug = {op: 'detach', path: link.path}
    const detached = expect(await call(office, unplug, 'unplug'), {path: '0'})
    assert.deepEqual(await call(office, unplug, 'unplug'), detached)
    expect(await call(guest, {op: 'snapshot', path: via}), {error: 'noRoute'})
    // Removing slot 0 must not shift slot 1. Both paths select one live cursor.
    expect(await call(guest, {op: 'snapshot', cursor: held.cursor}), {position: 4, cells: third})
    expect(await call(office, {...attach, slot: 0}), {path: '0'})
    expect(await call(guest, {op: 'snapshot', cursor: held.cursor}), {position: 4, cells: third})
    expect(await call(guest, {op: 'snapshot', path: '0.1.0.2'}), {cells: ['inside', 'changed!']})
    // Reposition a link itself. Only the explicit address operation walks up.
    const before = await call(office, {op: 'open', position: 0})
    expect(await call(office, {op: 'edit', cursor: before.cursor, remove: 0,
        baseRevision: before.revision, cells: [null]}), {})
    expect(await call(guest, {op: 'address', cursor: held.cursor}), {path: '1.0'})
    const parentCursor = await call(guest, {op: 'open', path: '1.1.0'})
    expect(await call(guest, {op: 'snapshot', from: parentCursor.cursor, path: '2'}), {cells: ['inside', 'changed!']})
    expect(await call(guest, {op: 'move', cursor: held.cursor, position: 1}), {position: 1})
    expect(await call(guest, {op: 'snapshot', cursor: held.cursor}), {cells: third})
    expect(await call(guest, {op: 'snapshot', path: '2.0'}), {cells: third})
    expect(await call(guest, {op: 'detach', path: '1'}), {error: 'denied'})
    // No upstream prefix is required or returned for a relative creation.
    const relativeChild = expect(await call(guest, {op: 'create', from: parentCursor.cursor,
        cells: ['personal note']}), {path: '3', revision: 0})
    expect(await call(guest, {op: 'open', from: parentCursor.cursor, path: relativeChild.path}),
        {cells: ['personal note']})
    expect(await call(guest, {op: 'snapshot', path: '1.1.0.3'}), {cells: ['personal note']})
    expect(await call(guest, {op: 'snapshot', from: parentCursor.cursor, path: 2}), {error: 'badPath'})
    expect(await call(office, {op: 'create', path: '2', cells: ['via second link']}), {path: '2.5'})
    await stop(office)
    expect(await call(guest, {op: 'snapshot', path: via}), {error: 'outcomeUnknown'})
    expect(await call(board, {op: 'snapshot', path}), {revision: 3, cells: third})
    expect(await call(anna, {op: 'close', cursor: left.cursor}), {revision: 3})
    expect(await call(anna, {op: 'snapshot', cursor: left.cursor}), {error: 'unknownCursor'})
    console.log('Mix HTTP: attach, second link, detach, reattach, stable cursor and independent lifetime OK')

    // A running editor becomes an owner. Its own first slot and board's
    // first slot now belong to different documents, both still available.
    expect(await call(boris, {op: 'branch'}), {node: true, owner: 'boris'})
    expect(await call(boris, {op: 'node'}), {service: 'boris', node: true, owner: 'boris'})
    expect(await call(boris, {op: 'create', cells: [null, 7]}), {path: '0', revision: 0, cells: [null, 7]})
    expect(await call(anna, {op: 'snapshot', path}), {revision: 3, cells: third})
    const local = expect(await call(boris, {op: 'open', path: '0'}), {cells: [null, 7]})
    assert.notEqual(local.cursor, right.cursor)
    expect(await call(boris, {op: 'snapshot', cursor: right.cursor}), {revision: 3, cells: third})
    expect(await call(boris, {op: 'close', cursor: right.cursor}), {revision: 3})
    expect(await call(boris, {op: 'snapshot', cursor: local.cursor}), {revision: 0, cells: [null, 7]})
    await stop(board)
    expect(await call(boris, {op: 'snapshot', path: '0'}), {revision: 0, cells: [null, 7]})
    for (const service of [anna, boris, guest]) await stop(service)
    console.log('Mix HTTP: independent in-memory branch without restart OK')

    // A fresh network tests the exact five LMX examples from the guide.
    const guide = readFileSync(new URL('./README.md', import.meta.url), 'utf8')
    const samples = [...guide.matchAll(/^```lmx\n([\s\S]*?)^```$/gm)].map(match => match[1])
    assert.equal(samples.length, 5)
    const tasks = await start('board', {peers: ['office', 'anna', 'boris']})
    const a = await start('anna', {parent: tasks})
    const b = await start('boris', {parent: tasks})
    const hub = await start('office', {links: [tasks]})
    expect(await packet(tasks, samples[0], 'board-1'), {path: '0', revision: 0})
    expect(await packet(a, samples[1], 'anna-1'), {position: 1, cursor: 'c1'})
    const rightGap = await call(b, {op: 'open', path: '0', position: 1})
    expect(await packet(a, samples[2], 'anna-2'), {position: 1, revision: 1,
        cells: ['Планы', 'На сегодня', 'Прочитать главу']})
    expect(await call(b, {op: 'snapshot', cursor: rightGap.cursor}), {position: 2})
    expect(await packet(hub, samples[3], 'connect-1'), {path: '0'})
    expect(await call(hub, {op: 'snapshot', path: '0.0'}), {cells: ['Планы', 'На сегодня', 'Прочитать главу']})
    expect(await packet(hub, samples[4], 'disconnect-1'), {path: '0'})
    expect(await call(hub, {op: 'snapshot', path: '0.0'}), {error: 'noRoute'})
    for (const service of [hub, tasks, a, b]) await stop(service)
    console.log('WWM: all five handbook messages passed verbatim')
    if (process.env.LMX_WWM_STRESS === '1') await stress()
    // Let pending fs.watch events run before checking the directories.
    await new Promise(resolve => setImmediate(resolve))
    for (const {cwd, files} of directories) {
        assert.deepEqual([...files], [], 'transient files in ' + cwd)
        assert.deepEqual(readdirSync(cwd), [], 'files left behind in ' + cwd)
    }
    console.log('WWM: independent IPv4 endpoints, empty working directories and no temporary files OK')
} finally {
    for (const service of running) service.child.kill('SIGKILL')
    await Promise.allSettled([...running].map(service => service.exited))
    for (const {cwd, watcher} of directories) {
        watcher.close()
        rmSync(cwd, {recursive: true, force: true})
    }
}
