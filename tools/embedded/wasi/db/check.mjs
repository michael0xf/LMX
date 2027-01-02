import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {postgresOptions, postgresDatabase, mongoDatabase, escapeBytea, unescapeBytea,
        findCommand, insertCommand} from './index.mjs';

export function checkDB() {
  const mod = new WebAssembly.Module(readFileSync(new URL('./db.wasm', import.meta.url)));
  assert(WebAssembly.Module.imports(mod).every(item => item.module === 'wasi_snapshot_preview1'));
  assert.equal(postgresDatabase('postgresql://127.0.0.1/sample%20db'), 'sample db');
  assert.deepEqual(postgresOptions("host=db1 port=5432 dbname='база 2'"), {host:'db1',port:'5432',dbname:'база 2'});
  assert.deepEqual(postgresOptions('postgres://u@db1:5432,db2:5433/test?sslmode=require'),
                   {user:'u',host:'db1,db2',port:'5432,5433',dbname:'test',sslmode:'require'});
  assert.throws(() => postgresOptions('badoption=x'), /Invalid/);
  assert.throws(() => postgresDatabase('postgresql://db/%ZZ'), /Invalid/);
  assert.equal(escapeBytea(Buffer.from([0,39,92,255])), String.raw`\\000''\\\\\\377`);
  assert.deepEqual(unescapeBytea(String.raw`\x000102ff`), Buffer.from([0,1,2,255]));
  assert.deepEqual(unescapeBytea(String.raw`A\000\377`), Buffer.from([65,0,255]));
  assert.equal(mongoDatabase('mongodb://127.0.0.1/demo?appName=LMX'), 'demo');
  assert.equal(mongoDatabase('mongodb+srv://host/%D0%98'), 'И');
  assert.equal(mongoDatabase('mongodb://host/'), null);
  assert.throws(() => mongoDatabase('mongodb://host/bad%2fdb'), /Invalid/);
  assert.throws(() => mongoDatabase('mongodb://host/%ZZ'), /Invalid/);
  const filter = {n:{$gte:3}, source:'тест'};
  const query = findCommand('items',filter,'majority');
  assert.deepEqual(query.command, {find:'items',filter,readConcern:{level:'majority'}});
  const insert = insertCommand('items',{n:42},{journal:true,timeout:1500});
  assert.deepEqual(insert.command, {insert:'items',documents:[{n:42}],writeConcern:{w:'majority',j:true,wtimeout:1500}});
  for (const result of [query,insert]) {
    assert.equal(result.bytes.readUInt32LE(0),result.bytes.length);
    assert.equal(result.bytes.at(-1),0);
  }
  assert.throws(() => insertCommand('items',{n:3},{w:0,journal:true}), /Invalid/);
  return ['liblmx_pq.a','libmongoc2.a'];
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  console.log('WASI database checks passed:', checkDB().join(', '));
