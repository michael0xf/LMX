// Exercise the actual packaged wire drivers without external accounts.
// Disposable loopback peers implement only the packets exercised by check.c.
// SQL statements run against separate in-memory SQLite databases.
import {createServer} from 'node:net';
import {createRequire} from 'node:module';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {DatabaseSync} from 'node:sqlite';
import assert from 'node:assert/strict';

const [wasm,abi] = process.argv.slice(2);
const load = createRequire(resolve(abi,'clients/package.json'));
const BSON = load('bson');
function sql() {
  const db = new DatabaseSync(':memory:');
  db.exec('CREATE TABLE events (n INT)');
  return statement => {
    const query = db.prepare(statement);
    const fields = query.columns().map(c=>c.name);
    query.setReturnArrays(true);
    return {fields, rows:query.all().map(row=>row.map(x=>x===null ? null : String(x)))};
  };
}
const cat = (...parts) => Buffer.concat(parts.map(x=>Buffer.isBuffer(x)?x:Buffer.from(x)));
function u16(n) {const b=Buffer.alloc(2); b.writeUInt16BE(n); return b;}
function i32(n) {const b=Buffer.alloc(4); b.writeInt32BE(n); return b;}
const le = n => i32(n).reverse();
function packets(socket, size, handle) {
  let data = Buffer.alloc(0);
  socket.on('data', chunk => {
    data = cat(data,chunk);
    while (data.length >= 5 && data.length >= size(data)) {
      const n = size(data);
      assert.ok(n>=5);
      handle(data.subarray(0,n));
      data = data.subarray(n);
    }
  });
}
const pg = createServer(socket=>{
  let startup = true, tx = 'I', statement, bound;
  const run = sql();
  const send = (tag,...parts) => {
    const data = cat(...parts);
    socket.write(cat(tag,i32(data.length+4),data));
  };
  packets(socket,b=>startup?b.readInt32BE(0):b.readInt32BE(1)+1,p=>{
    if (startup) {
      startup=false;
      send('R',i32(0));
      send('Z',tx);
      return;
    }
    switch (String.fromCharCode(p[0])) {
      case 'P': statement=p.toString('utf8',6,p.indexOf(0,6));send('1');break;
      case 'B':
        if (statement === 'SELECT $1::bytea') {
          assert.equal(p.readInt16BE(9),1);
          assert.equal(p.readInt32BE(13),3);
          bound = p.subarray(17,20);
          assert.deepEqual(bound,Buffer.from([255,0,128]));
          assert.equal(p.readInt16BE(22),1);
        }
        send('2'); break;
      case 'D': break;
      case 'E': {
        if (statement === 'SELECT $1::bytea') {
          send('T',u16(1),'bytes\0',i32(0),u16(0),i32(17),u16(65535),i32(-1),u16(1));
          send('D',u16(1),i32(bound.length),bound);
          send('C','SELECT 1\0');
          break;
        }
        const {fields,rows}=statement==="SET client_encoding TO 'UTF8'" ? {fields:[],rows:[]} : run(statement);
        if (fields.length) {
          send('T',u16(fields.length),...fields.map(f=>cat(f,'\0',i32(0),u16(0),i32(25),u16(65535),i32(-1),u16(0))));
          for (const row of rows)
            send('D',u16(row.length),...row.map(x=>x===null?i32(-1):cat(i32(Buffer.byteLength(x)),x)));
        } else send('n');
        if (statement==='BEGIN') tx='T';
        if (statement==='ROLLBACK') tx='I';
        send('C',statement.split(' ')[0],'\0');
        break;
      }
      case 'S': send('Z',tx); break;
      case 'X': socket.end(); break;
      default: throw Error('unexpected PostgreSQL packet');
    }
  });
});
const mysql = load('mysql2').createServer(c=>{
  const run = sql();
  c.on("quit",()=>c.close());
  c.stream.prependListener("data",chunk=>{ if (chunk[3]===0) c._resetSequenceId(); });
  c.serverHandshake({protocolVersion:10,serverVersion:'8.0.38',connectionId:1,
    statusFlags:2,characterSet:45,capabilityFlags:0x00088209});
  c.on('stmt_prepare',query=>{
    assert.equal(query,'SET @lmx_filter = ?');
    const {Packet,ColumnDefinition} = createRequire(load.resolve('mysql2'))('./lib/packets/index.js');
    const header = cat(Buffer.alloc(5),le(1),u16(0),[1,0,0,0,0]);
    c.writePacket(new Packet(0,header,0,header.length));
    c.writePacket(ColumnDefinition.toPacket({catalog:'def',schema:'',table:'',orgTable:'',
      name:'?',orgName:'',characterSet:45,columnLength:20,columnType:8,flags:0,decimals:0}));
    c.writeEof();
  });
  c.on('stmt_execute',id=>{assert.equal(id,1);c.writeOk({serverStatus:2});});
  c.on('packet',(p,known,cmd)=>{
    if (cmd===23) {
      const body = p.buffer.subarray(p.start+4,p.end);
      assert.equal(body[12],8);
      assert.equal(body.readBigInt64LE(14),9223372036854775807n);
    }
  });
  c.on('query',text=>{
    const {fields,rows} = run(text);
    if (!fields.length) return c.writeOk({serverStatus:2});
    c.writeColumns(fields.map(name=>({catalog:'def',schema:'demo',table:'',orgTable:'',
      name,orgName:name,characterSet:45,columnLength:128,columnType:253,flags:0,decimals:0})));
    for (const row of rows) c.writeTextRow(row);
    c.writeEof();
  });
});
const mongo = createServer(socket=>{
  packets(socket,b=>b.readInt32LE(0),p=>{
    const old = p.readInt32LE(12) === 2004;
    const offset = old ? p.indexOf(0,20)+9 : 21;
    const q = BSON.deserialize(p.subarray(offset));
    let result;
    if (q.ismaster || q.isMaster || q.hello) {
      result={ok:1,ismaster:true,isWritablePrimary:true,helloOk:true,minWireVersion:0,maxWireVersion:21};
    } else if (q.ping) result={ok:1};
    else if (q.find) {
      assert.equal(q.filter.key,7);
      assert.equal(q.find,'events');
      result={ok:1,cursor:{id:BSON.Long.ZERO,ns:'demo.events',firstBatch:[{message:'Привет'}]}};
    } else throw Error('unexpected MongoDB command');
    const body=cat(old?cat(Buffer.alloc(16),le(1)):Buffer.alloc(5),BSON.serialize(result));
    socket.write(cat(le(body.length+16),le(1),p.subarray(4,8),le(old?1:2013),body));
  });
});
const servers = [pg,mysql._server,mongo];
try {
  for (const s of servers) {s.listen(0,'127.0.0.1'); await once(s,'listening');}
  const child = spawn(process.execPath,['--no-addons',fileURLToPath(new URL('./check.mjs',import.meta.url)),wasm,abi,
    ...servers.map(s=>String(s.address().port))],{stdio:'inherit',timeout:45000});
  const [code]=await once(child,'exit');
  process.exitCode=code ?? 1;
} finally {for (const s of servers) s.close();}
