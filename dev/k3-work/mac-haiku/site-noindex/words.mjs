#!/usr/bin/env node
// mac-haiku: the answers of the site's own search code (html/site-search-core.mjs, the worker's steps) to fixed queries, over one
// index folder (manifest.json and its packed parts). Nothing is read from the worker or the page: the same functions are called,
// and only the reader of files is replaced (readPackedJSON takes a fetcher; Node's fetch does not read file: URLs).
//
//   node words.mjs CORE_MODULE INDEX_FOLDER QUERIES_JSON OUT_JSON
//
// QUERIES_JSON is a JSON array of strings. OUT_JSON gets, per query: the candidate parts, the documents searched, the number of
// documents with a match, the total matches, a digest of the full results (every field of searchDocument's result, in path order),
// and the first results. Parts are read again for each query (no cache: an unpacked index is several gigabytes).

import {readFile, writeFile} from 'node:fs/promises';
import {pathToFileURL, fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';

const [coreFile, indexFolder, queriesFile, outFile] = process.argv.slice(2);
if (!outFile) {
  console.error('usage: node words.mjs CORE_MODULE INDEX_FOLDER QUERIES_JSON OUT_JSON');
  process.exit(2);
}
const core = await import(pathToFileURL(coreFile).href);
const {SEARCH_FORMAT, NORMALIZATION, candidateShards, searchDocument, readPackedJSON} = core;

const base = pathToFileURL(indexFolder.endsWith('/') ? indexFolder : indexFolder + '/');
const manifestURL = new URL('manifest.json', base);
const manifestBytes = await readFile(fileURLToPath(manifestURL));
const manifest = JSON.parse(manifestBytes.toString('utf8'));
if (manifest.format !== SEARCH_FORMAT || manifest.normalization !== NORMALIZATION)
  throw new Error('Unsupported search index version');

const fetcher = async url => {
  const bytes = await readFile(fileURLToPath(url));
  return {ok: true, status: 200, arrayBuffer: async () => bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength)};
};
const packed = metadata => {
  if (!/^(?:routing|shard)-[0-9a-f]{64}\.json\.gz$/.test(metadata.path)) throw new Error('Invalid search index path');
  return new URL(metadata.path, manifestURL);
};
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const hashOf = value => sha(JSON.stringify(value));

const routing = await readPackedJSON(packed(manifest.routing), manifest.routing, undefined, fetcher);
const queries = JSON.parse(await readFile(queriesFile, 'utf8'));
const answers = [];
for (const query of queries) {
  const started = performance.now();
  const candidates = candidateShards(query, routing, manifest.shards.length);
  let documents = 0;
  const results = [];
  for (const index of candidates) {
    const metadata = manifest.shards[index];
    if (!metadata) throw new Error('Invalid search shard');
    const shard = await readPackedJSON(packed(metadata), metadata, undefined, fetcher);
    if (shard.format !== 'lmx.site-search-shard.v1') throw new Error('Invalid search shard version');
    for (const document of shard.documents) {
      documents++;
      const result = await searchDocument(document, query);
      if (result) results.push(result);
    }
  }
  results.sort((a, b) => (a.path < b.path ? -1 : a.path > b.path ? 1 : (a.language || '') < (b.language || '') ? -1 :
    (a.language || '') > (b.language || '') ? 1 : (a.anchor || '') < (b.anchor || '') ? -1 : (a.anchor || '') > (b.anchor || '') ? 1 : 0));
  answers.push({
    query,
    candidate_parts: candidates.length,
    documents_searched: documents,
    documents_with_match: results.length,
    total_matches: results.reduce((sum, result) => sum + result.matches, 0),
    digest: hashOf(results),
    milliseconds: Math.round(performance.now() - started),
    first: results.slice(0, 5).map(({path, language, kind, matches, anchor, line, match}) =>
      ({path, language, kind, matches, anchor, line, match})),
  });
  console.error(`${query}: parts ${candidates.length}, documents with match ${results.length}`);
}
const out = {
  index: indexFolder,
  manifest_sha256: sha(manifestBytes),
  shards: manifest.shards.length,
  routing_sha256: manifest.routing.sha256,
  documents_in_manifest: manifest.documents ?? null,
  queries: answers,
};
await writeFile(outFile, JSON.stringify(out, null, 1) + '\n', 'utf8');
console.log(JSON.stringify({written: outFile, queries: answers.length}));
