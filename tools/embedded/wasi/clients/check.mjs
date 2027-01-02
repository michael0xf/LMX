// Exercise all four clients without a database service or external network.
import assert from 'node:assert/strict';
import {createServer} from 'node:net';
import {once} from 'node:events';
import {pathToFileURL} from 'node:url';
import {database, redis} from './index.mjs';

export async function checkClients() {
    const [pg, mysql, mongo] = await Promise.all([import('pg'), import('mysql2'), import('mongodb')]);
    assert.equal(typeof pg.Client, 'function');
    assert.equal(typeof mysql.default.createConnection, 'function');
    assert.equal(typeof mongo.MongoClient, 'function');
    await assert.rejects(database('postgresql', {uri:'invalid'}, 'SELECT 1'), /Invalid PostgreSQL/);
    await assert.rejects(database('mysql', {host:'example.test'}, 'SELECT 1'), /CA file/);
    await assert.rejects(database('mongodb', {database:'demo', collection:'items'}, '[]'), /filter/);
    await assert.rejects(database('mysql', {}, 'SELECT 1', 0), /row limit/);
    await assert.rejects(redis([]), /arguments/);
    const requests = [];
    const server = createServer(socket => {
        let wire = '';
        socket.setEncoding('utf8');
        socket.on('data', part => {
            wire += part;
            if (!wire.endsWith('ключ\r\n')) return;
            requests.push(wire);
            socket.write('*3\r\n$4\r\nте');
            setImmediate(() => socket.end('\r\n:-9223372036854775807\r\n$-1\r\n'));
        });
    });
    server.listen(0,'127.0.0.1');
    await once(server,'listening');
    try {
        const run = () => redis(['GET','ключ'], '127.0.0.1', server.address().port);
        const results = await Promise.all([run(),run()]);
        assert.equal(requests.length, 2);
        for (const wire of requests) assert.equal(wire, '*2\r\n$3\r\nGET\r\n$8\r\nключ\r\n');
        for (const row of results) assert.deepEqual(row, ['те','-9223372036854775807',null]);
    } finally { server.close(); }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    await checkClients();
    console.log('Portable Node clients loaded and concurrent WASI Redis requests passed');
}
