// Extra CI coverage with disposable database servers. No existing databases,
// bind mounts or non-loopback published ports. Run against the extracted ZIP.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {randomBytes} from 'node:crypto';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {setTimeout as delay} from 'node:timers/promises';

const {openHost} = await import(pathToFileURL(resolve(process.argv[2],'host/index.mjs')));
const db=openHost().network.database;
function docker(args, env={}, timeout=20000) {
  return execFileSync('docker',args,{encoding:'utf8',timeout,env:{...process.env,...env},
    stdio:['ignore','pipe','pipe']}).trim();
}
async function server(image,port,env,initialize,query) {
  const id=docker(['run','-d','--rm','-p','127.0.0.1::'+port,
    ...Object.keys(env).flatMap(name=>['-e',name]),image],env,180000);
  try {
    const endpoint=docker(['port',id,port+'/tcp']);
    assert.match(endpoint,/^127\.0\.0\.1:\d+$/);
    for (let attempt=0; ; ++attempt) {
      try {
        docker(['exec',id,...initialize]);
        break;
      } catch(e) {
        if (attempt>=45) throw e;
        await delay(1000);
      }
    }
    query(Number(endpoint.split(':')[1]));
    console.log(image,'integration passed');
  } finally {
    docker(['rm','-f',id]);
  }
}
await server('mongo:7.0',27017,{},['mongosh','--quiet','--eval',
  'db.getSiblingDB("lmx_test").items.insertOne({_id:1,answer:NumberInt(42),msg:"Привет"})'],port=>{
  const options={uri:'mongodb://127.0.0.1:'+port+'/?directConnection=true&serverSelectionTimeoutMS=5000',
    database:'lmx_test',collection:'items'};
  const result=db('mongodb',options,'{"msg":"Привет"}');
  assert.equal(result.rows.length,1);
  assert.equal(JSON.parse(result.rows[0][0]).answer.$numberInt,'42');
  assert.equal(db('mongodb',options,'{"answer":0}').rows.length,0);
});
const password=randomBytes(24).toString('hex');
await server('mariadb:11.8',3306,{MARIADB_USER:'lmx',MARIADB_PASSWORD:password,
  MARIADB_DATABASE:'lmx_test',MARIADB_ROOT_PASSWORD:randomBytes(24).toString('hex')},
  ['healthcheck.sh','--connect','--innodb_initialized'],port=>{
    const options={host:'127.0.0.1',port,database:'lmx_test',user:'lmx',password};
    assert.deepEqual(db('mysql',options,"SELECT 6*7 AS answer, 'Привет' AS msg, NULL AS absent").rows,
      [['42','Привет',null]]);
    assert.deepEqual(db('mysql',options,'SELECT 1 AS n UNION ALL SELECT 2',1).rows,[['1']]);
});
