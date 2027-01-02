// Use the already packaged drivers. This worker owns all connections,
// prepared statements, cursors and sessions until close or termination.
import {workerData} from 'node:worker_threads';
import {createRequire} from 'node:module';
import {join} from 'node:path';
const {abi, port} = workerData;
const load = createRequire(join(abi, 'clients', 'package.json'));
const BSON = load('bson');
const links = new Map();
let sequence = 0;
function check(ok) { if (!ok) throw Error('Unsupported database operation'); }
function save(entry) {
  const id = ++sequence;
  links.set(id, entry);
  return id;
}
function sqlRows(fields, rows) {
  check(fields.length <= 4096 && rows.length * fields.length <= 1000000);
  const cells = [];
  let size = 0;
  for (const row of rows) {
    check(row.length === fields.length);
    for (const value of row) {
      if (value === null) { cells.push(null); continue; }
      const bytes = Buffer.isBuffer(value) ? value : Buffer.from(value);
      size += bytes.length;
      check(size <= 16*1024*1024);
      const data = Buffer.alloc(bytes.length + 1);
      bytes.copy(data);
      cells.push(data);
    }
  }
  return {columns: fields.length, fields, rows: rows.length, cells};
}

// pg-protocol's default DataRow decoder converts even binary data to UTF-8.
// Change only this connection's DataRow length-delimited fields to Buffers,
// leaving the regular parser in charge of framing, TLS, errors and metadata.
function rawPostgres(client) {
  const {Parser} = load('pg-protocol/dist/parser');
  client.connection.attachListeners = function(stream) {
    const parser = new Parser();
    const packet = parser.handlePacket.bind(parser);
    const read = parser.reader.string;
    parser.handlePacket = function(offset, code, length, bytes) {
      if (code !== 68) return packet(offset, code, length, bytes);
      this.reader.string = this.reader.bytes;
      try { return packet(offset, code, length, bytes); }
      finally { this.reader.string = read; }
    };
    stream.on('data', data => parser.parse(data, msg => {
      if (this._emitMessage) this.emit('message', msg);
      this.emit(msg.name === 'error' ? 'errorMessage' : msg.name, msg);
    }));
  };
}
async function openPG(q) {
  const keys = ['op','id','host','port','dbname','user','password','sslmode','sslrootcert',
                'sslcert','sslkey','connect_timeout','application_name','options'];
  check(Object.keys(q).every(k => keys.includes(k)));
  const {host = '127.0.0.1', port = '5432', dbname, user, password = '', sslmode = 'verify-full'} = q;
  check(host && !host.includes(',') && !host.includes('/') && /^[0-9]+$/.test(port) &&
        +port > 0 && +port <= 65535 && dbname && user && ['verify-full','disable'].includes(sslmode));
  const {Client} = load('pg');
  const client = new Client({host, port: +port, user, database: dbname, password: async () => password,
    application_name: q.application_name, options: q.options,
    ssl: sslmode === 'verify-full' && {rejectUnauthorized:true, ca:q.sslrootcert, cert:q.sslcert, key:q.sslkey},
    connectionTimeoutMillis: Math.min(10000, Number(q.connect_timeout || 10) * 1000),
    statement_timeout: 30000, query_timeout: 32000});
  rawPostgres(client);
  const state = {kind:'pg',client};
  client.on('error', () => { state.broken = true; });
  try { await client.connect(); }
  catch (e) { await client.end().catch(() => {}); throw e; }
  return {id:save(state), host, port, dbname};
}
async function queryPG(s, q) {
  // The pg driver passes this array to Parse as OIDs, and asks the same
  // object for individual field decoders. Preserve both text and bytea.
  const types = q.types;
  types.getTypeParser = () => value => Buffer.from(value);
  const client = s.client;
  try {
    const result = await client.query({text:q.sql, values:q.values, types, binary:q.binary,
      rowMode:'array', queryMode:'extended'});
    const fields = result.fields.map(f => ({name:f.name, type:f.dataTypeID}));
    return {...sqlRows(fields, result.rows), command:result.command, tx:client.getTransactionStatus()};
  } catch (e) {
    if (!s.broken && e.severity === 'ERROR') {
      // Wait for ReadyForQuery before observing the transaction state.
      if (!client.readyForQuery)
        await new Promise(resolve => client.connection.once('readyForQuery',resolve));
      return {refused:1, tx:client.getTransactionStatus()};
    }
    throw e;
  }
}
async function openMy(q) {
  const client = await load('mysql2/promise').createConnection({
    host:q.host, port:q.port, user:q.user, password:q.password, database:q.database,
    flags:'-LOCAL_FILES,-MULTI_STATEMENTS', multipleStatements:false,
    charset:'UTF8MB4_GENERAL_CI', rowsAsArray:true, typeCast:f => f.buffer(),
    connectTimeout:10000, ssl:q.ca ? {ca:q.ca,rejectUnauthorized:true,verifyIdentity:true} : undefined
  });
  const state = {kind:'my',client};
  client.on('error', () => {state.broken = true;});
  return {id:save(state)};
}
const fieldMy = f => ({name:f.name, type:f.columnType, charset:f.characterSet});
async function queryMy(s, q) {
  let response;
  switch (q.op) {
    case 'my.prepare': {
      check(!s.stmt);
      s.stmt = await s.client.prepare(q.sql);
      const st = s.stmt.statement;
      check(st.parameters.length === st.parameterCount);
      return {...sqlRows(st.parameters.map(fieldMy),[]),statement:st.id,results:st.columns.length};
    }
    case 'my.release':
      check(s.stmt);
      await s.stmt.close();
      s.stmt = null;
      return {};
    case 'my.execute':
      check(q.statement === s.stmt.statement.id);
      // Carry the original Trilogy wire types, including signed 64-bit
      // integers and the distinction between binary and UTF-8 text.
      const typed = load('mysql2').TypedParameter;
      response = await s.stmt.execute(q.values.map(v =>
        v === null ? null : typeof v === 'bigint' ? typed.LONGLONG(v) :
        typeof v === 'number' ? typed.DOUBLE(v) : Buffer.isBuffer(v) ? typed.BLOB(v) : typed.STRING(v)));
      break;
    case 'my.query':
      response = await s.client.query({sql:q.sql, timeout:30000});
      break;
    default: throw Error('Invalid operation');
  }
  const [rows, fields] = response;
  if (fields) return sqlRows(fields.map(fieldMy),rows);
  return {affected:rows.affectedRows, warnings:rows.warningStatus, status:rows.serverStatus};
}

function openMongo(q) {
  const {MongoClient} = load('mongodb');
  const options = new URLSearchParams(q.uri.split('?').slice(1).join('?'));
  // Do not let a guest URI make the driver open files, load plugins, or use
  // host cloud credentials. The writable Commander operations need a primary.
  const allowed = new Set(['ssl','tls','authsource','authmechanism','replicaset','directconnection',
    'serverselectiontimeoutms','sockettimeoutms','connecttimeoutms','appname','retryreads',
    'retrywrites','w','journal','readpreference','maxpoolsize','compressors']);
  for (const [key,val] of options) {
    check(allowed.has(key.toLowerCase()));
    if (key.toLowerCase() === 'authmechanism') check(/^SCRAM-SHA-(1|256)$/i.test(val));
  }
  const client = new MongoClient(q.uri,{retryWrites:false});
  const o = client.options;
  const first = o.hosts[0];
  check(!first?.socketPath && !o.tlsInsecure && !o.tlsAllowInvalidCertificates && !o.tlsAllowInvalidHostnames);
  const id = save({kind:'mongo',client,sessions:new Map(),cursors:new Map()});
  return {id,host:first?.host || '',port:first?.port || 0,srv:o.srvHost || '',
    database:q.database,w0:o.writeConcern?.w === 0 ? 1 : 0};
}
const decodeDoc = raw => BSON.deserialize(raw,{promoteValues:false});
const encodeDoc = doc => Buffer.from(BSON.serialize(doc));
async function mongo(s,q) {
  const client = s.client;
  const db = q.database && client.db(q.database);
  const opts = q.options ? BSON.deserialize(q.options) : {};
  if (opts.lmxSession) {
    opts.session = s.sessions.get(opts.lmxSession);
    check(opts.session);
    delete opts.lmxSession;
  }
  if (opts.serverId) { check(opts.serverId === q.id); delete opts.serverId; }
  const collection = q.collection && db.collection(q.collection);
  const add = cursor => {
    const cursorId = ++sequence;
    s.cursors.set(cursorId,cursor);
    return {cursorId};
  };
  const session = s.sessions.get(q.session);
  const cursor = s.cursors.get(q.cursorId);
  const raw = {promoteValues:false};
  switch (q.op) {
    case 'mongo.hello': {
      const hello = await client.db('admin').command({hello:1},raw);
      check(hello.isWritablePrimary);
      return {kind:hello.msg === 'isdbgrid' ? 'Mongos' : hello.setName ? 'RSPrimary' : 'Standalone',
        data:encodeDoc(hello)};
    }
    case 'mongo.names': {
      const list = await db.listCollections(opts.filter || {},{nameOnly:true}).toArray();
      return {names:list.map(v=>v.name)};
    }
    case 'mongo.metadata': return add(db.listCollections(opts.filter || {},raw));
    case 'mongo.find':
      if (q.primary) opts.readPreference = 'primary';
      return add(collection.find(decodeDoc(q.data),{...opts,...raw}));
    case 'mongo.next': {
      const doc = await cursor.next();
      return doc ? {data:encodeDoc(doc)} : {};
    }
    case 'mongo.dispose':
      s.cursors.delete(q.cursorId);
      await cursor.close();
      return {};
    case 'mongo.session': {
      const id = ++sequence;
      s.sessions.set(id,client.startSession());
      return {id};
    }
    case 'mongo.begin':
      session.startTransaction({readPreference:'primary',readConcern:{level:q.read},writeConcern:{w:'majority'}});
      return {active:session.inTransaction() ? 1 : 0};
    case 'mongo.commit': await session.commitTransaction(); return {};
    case 'mongo.abort': await session.abortTransaction(); return {};
    case 'mongo.end':
      s.sessions.delete(q.session);
      await session.endSession();
      return {};
    case 'mongo.insert': {
      const result = await collection.insertOne(decodeDoc(q.data),opts);
      check(result.acknowledged);
      return {data:encodeDoc({insertedCount:1})};
    }
    case 'mongo.delete': {
      const result = await collection.deleteOne(decodeDoc(q.data),opts);
      check(result.acknowledged);
      return {data:encodeDoc({deletedCount:result.deletedCount})};
    }
    case 'mongo.replace': {
      const result = await collection.replaceOne(decodeDoc(q.data),decodeDoc(q.replacement),opts);
      check(result.acknowledged);
      return {data:encodeDoc({matchedCount:result.matchedCount})};
    }
    case 'mongo.command': {
      const reply = await db.command(decodeDoc(q.data),{...opts,...raw,readPreference:'primary'});
      return {data:encodeDoc(reply)};
    }
    case 'mongo.adopt': {
      // A command has already run. Keep its first batch and session,
      // never issue the original command a second time.
      const {cursor} = decodeDoc(q.data);
      const split = cursor.ns.indexOf('.');
      check(split > 0);
      const target = client.db(cursor.ns.slice(0,split));
      const name = cursor.ns.slice(split+1);
      let id = cursor.id, batch = cursor.firstBatch, pos = 0;
      const command = cmd => target.command(cmd,{...opts,...raw,readPreference:'primary'});
      return add({
        async next() {
          if (pos === batch.length && !id.isZero()) {
            const response = await command({getMore:id,collection:name});
            id = response.cursor.id; batch = response.cursor.nextBatch; pos = 0;
          }
          return pos < batch.length ? batch[pos++] : null;
        },
        async close() { if (!id.isZero()) await command({killCursors:name,cursors:[id]}); }
      });
    }
    default: throw Error('Invalid MongoDB operation');
  }
}

async function run(q) {
  if (q.op === 'pg.open') return openPG(q);
  if (q.op === 'my.open') return openMy(q);
  if (q.op === 'mongo.open') return openMongo(q);
  const s = links.get(q.id);
  check(s);
  if (q.op === 'close') {
    links.delete(q.id);
    if (s.kind === 'mongo') await s.client.close();
    else await s.client.end();
    return {};
  }
  check(!s.broken && q.op.startsWith(s.kind+'.'));
  if (s.kind === 'pg' && q.op === 'pg.query') return queryPG(s,q);
  if (s.kind === 'my') return queryMy(s,q);
  return mongo(s,q);
}
port.on('message', async ({data, state}) => {
  let result;
  try {
    const q = BSON.deserialize(data,{promoteBuffers:true,useBigInt64:true});
    result = BSON.serialize({ok:1,...await run(q)});
    check(result.length <= 32*1024*1024);
  } catch (e) {
    // Diagnostics can include credentials, complete queries or documents.
    const code = e.fatal ? 0 : e.errno || e.code;
    result = BSON.serialize({error:Number.isSafeInteger(code) ? code : 0});
  }
  port.postMessage(result);
  Atomics.store(state,0,1);
  Atomics.notify(state,0);
});
