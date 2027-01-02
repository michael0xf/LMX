// Convenience API for trusted JS applications. All network methods are async.
import {openLibraries} from '../libraries.mjs';
import {system} from '../system/index.mjs';
import {vector} from '../scientific.mjs';
import {parseIP,endpoint,sha256,get} from '../network.mjs';
import {database,redis} from '../clients/index.mjs';
import {postgresDatabase,mongoDatabase} from '../db/index.mjs';
import {parseURI} from '../event/index.mjs';
import {sftp} from '../sftp/index.mjs';

const sys=system(await openLibraries());
export function openHost() {
  return {
    system:sys,science:{vector},sftp,
    network:{parseIP,endpoint,sha256,parseURI,curlGet:get,database,redis,postgresDatabase,mongoDatabase,
             encodeURL:sys.encodeURL,bsonJSON:sys.bsonJSON,hex:s=>Buffer.from(s).toString('hex')}
  };
}
