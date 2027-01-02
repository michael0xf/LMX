// Native handles are confined to a trusted Node program. The guest bridge
// passes only bounded UTF-8 strings and has no access to Koffi or symbols.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
import {network} from './net.mjs';
import {system} from './system.mjs';
import {sftp} from './sftp.mjs';
import {science} from './science.mjs';

let loaded;
export function openHost() {
  if (loaded) return loaded;
  if (process.platform !== 'linux' || process.arch !== 'x64')
    throw Error('The optional host provider needs Linux x86-64. Portable WASI is available without --host.');
  const here = new URL('./',import.meta.url);
  const info = JSON.parse(readFileSync(new URL('host.json',here),'utf8'));
  for (const path of ['node_modules/koffi/build/koffi/linux_x64/koffi.node','liblmx_host.so','liblmx_science.so']) {
    const bytes=readFileSync(new URL(path,here));
    if (createHash('sha256').update(bytes).digest('hex')!==info.sha256[path]) throw Error('Changed file: '+path);
  }
  const koffi = createRequire(import.meta.url)('./node_modules/koffi/index.js');
  const images = new Map();
  function image(file) {
    if (!images.has(file)) images.set(file,koffi.load(fileURLToPath(new URL(file,here)),{deep:true}));
    return images.get(file);
  }
  const lib=image('liblmx_host.so');
  loaded=Object.freeze({
    system:system(lib), network:network(koffi,lib), sftp:sftp(koffi,lib),
    // The scientific image is the only part that needs Open MPI.
    get science() { return science(image('liblmx_science.so')); },
    bind(archive, declaration) {
      if (!Object.hasOwn(info.archives,archive)) throw Error('Unknown host archive '+archive);
      return image(info.archives[archive].image).func(declaration);
    }
  });
  return loaded;
}
