import path from 'node:path';
import {fileURLToPath} from 'node:url';
const examples=path.resolve(process.env.LMX_EXAMPLES_ROOT||path.join(path.dirname(fileURLToPath(import.meta.url)),'..'));
process.env.LMX_DOCS_NEW_PARTS=path.join(path.dirname(examples),'patterns');
process.env.LMX_PUBLICATION_FILTER='../comparision/';
process.argv=process.argv.slice(0,2);
await import('../../patterns/tools/publish_workbooks.mjs');
