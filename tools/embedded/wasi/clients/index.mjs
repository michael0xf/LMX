// Explicit, trusted Node API. Importing this module opens no connections.
// Each request owns its connection. No database handles are exposed to WASM.
import {readFileSync} from 'node:fs';
import {postgresOptions} from '../db/index.mjs';
export {redis} from './redis.mjs';

const LIMIT = 1 << 20;
function text(value, max = LIMIT) {
    if (typeof value !== 'string' || value.includes('\0') || Buffer.byteLength(value) > max)
        throw TypeError('Expected bounded UTF-8 text without NUL');
    return value;
}
function portNumber(n) {
    if (!Number.isInteger(n) || n < 1 || n > 65535) throw RangeError('Invalid port');
    return n;
}

// Do not coerce numbers, dates or booleans to JavaScript types. The Linux
// provider returns text and SQL NULL, preserving duplicate column names.
function table(limit) {
    let remaining = LIMIT;
    const rows = [];
    function cell(value) {
        if (value === null) return null;
        remaining -= Buffer.byteLength(value);
        if (remaining < 0) throw RangeError('Large database result');
        return value;
    }
    return {
        rows,
        full: () => rows.length >= limit,
        add(row) { if (rows.length < limit) rows.push(row.map(cell)); },
        result(fields) {
            if (!fields?.length || fields.length > 512) throw Error('Expected 1 to 512 query columns');
            return {columns: fields.map(field => cell(field.name)), rows};
        }
    };
}

async function postgres({uri}, sql, limit) {
    const config = postgresOptions(text(uri, 8192));
    const supported = ['host','user','port','password','dbname','connect_timeout','sslmode',
                       'sslrootcert','sslcert','sslkey','application_name','options'];
    for (const key of Object.keys(config)) {
        if (!supported.includes(key)) throw Error('Unsupported PostgreSQL option: ' + key);
    }
    const {host = '127.0.0.1', port = '5432', user, dbname, password, sslmode,
           connect_timeout = '10', application_name, options} = config;
    if (host.includes(',')) throw Error('Specify one PostgreSQL host');
    if (!/^\d+$/.test(connect_timeout) || +connect_timeout < 1 || +connect_timeout > 600)
        throw RangeError('Invalid PostgreSQL connect_timeout');
    if (sslmode && !['disable','prefer','require','verify-ca','verify-full'].includes(sslmode))
        throw Error('Unsupported PostgreSQL sslmode');
    const local = host.startsWith('/') || ['localhost','::1','127.0.0.1'].includes(host);
    const tls = sslmode ? sslmode !== 'disable' : !local;
    const ssl = tls && {
        rejectUnauthorized: true,
        ...(config.sslrootcert && {ca:readFileSync(config.sslrootcert)}),
        ...(config.sslcert && {cert:readFileSync(config.sslcert)}),
        ...(config.sslkey && {key:readFileSync(config.sslkey)})
    };
    const {Client, Query} = await import('pg');
    const client = new Client({host, port:portNumber(Number(port)), user, database:dbname, password,
        ssl, application_name, options, connectionTimeoutMillis:Number(connect_timeout) * 1000,
        statement_timeout:10000});
    const result = table(limit);
    try {
        await client.connect();
        return await new Promise((resolve, reject) => {
            const query = new Query({text:sql, rowMode:'array', queryMode:'extended',
                types:{getTypeParser: () => value => value}});
            function finish(response) {
                try { resolve(result.result(response.fields)); } catch (err) { reject(err); }
            }
            query.on('row', (row, response) => {
                try {
                    result.add(row);
                    if (result.full()) finish(response);
                } catch (err) { reject(err); }
            });
            client.on('error', reject);
            query.on('error', reject);
            query.on('end', finish);
            client.query(query);
        });
    } finally {
        await client.end();
    }
}

async function mysql({host, port = 3306, database = '', user, password = '', ca = ''}, sql, limit) {
    if (!ca && !['127.0.0.1','::1'].includes(host))
        throw Error('A MySQL CA file is required outside loopback');
    const {default:driver} = await import('mysql2');
    const client = driver.createConnection({
        host:text(host,253), port:portNumber(port), user:text(user), password:text(password),
        database:text(database), charset:'utf8mb4', rowsAsArray:true, typeCast:field => field.string(),
        ssl:ca ? {ca:readFileSync(text(ca,4096)), rejectUnauthorized:true, verifyIdentity:true} : undefined,
        connectTimeout:10000, flags:'-LOCAL_FILES', multipleStatements:false
    });
    const result = table(limit);
    try {
        return await new Promise((resolve, reject) => {
            let columns;
            function finish() {
                try { resolve(result.result(columns)); } catch (err) { reject(err); }
            }
            client.on('error', reject);
            const query = client.query({sql, timeout:10000});
            query.on('error', reject);
            query.on('fields', fields => { columns = fields; });
            query.on('result', row => {
                try {
                    if (!Array.isArray(row)) throw Error('Expected MySQL query results');
                    result.add(row);
                    if (result.full()) finish();
                } catch (err) { reject(err); }
            });
            query.on('end', finish);
        });
    } finally {
        client.destroy();
    }
}

async function mongo({uri, database, collection}, query, limit) {
    if (!text(database,128) || !text(collection,256)) throw Error('Expected database and collection');
    const {MongoClient, BSON} = await import('mongodb');
    const filter = BSON.EJSON.parse(query, {relaxed:false});
    if (!filter || typeof filter !== 'object' || Array.isArray(filter)) throw Error('Expected MongoDB filter document');
    const client = new MongoClient(text(uri,8192), {promoteValues:false, connectTimeoutMS:10000, socketTimeoutMS:10000});
    const result = table(limit);
    try {
        const cursor = client.db(database).collection(collection).find(filter, {limit, signal:AbortSignal.timeout(10000)});
        for await (const document of cursor) {
            result.add([BSON.EJSON.stringify(document, {relaxed:false})]);
        }
        return result.result([{name:'document'}]);
    } finally {
        await client.close();
    }
}

export async function database(kind, options, query, limit = 100) {
    if (!Number.isInteger(limit) || limit < 1 || limit > 10000) throw RangeError('Invalid row limit');
    if (!text(query)) throw Error('Empty query');
    switch (kind) {
    case 'postgresql': return postgres(options, query, limit);
    case 'mysql': return mysql(options, query, limit);
    case 'mongodb': return mongo(options, query, limit);
    default: throw Error('Unknown database');
    }
}
