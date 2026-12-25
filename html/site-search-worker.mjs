import {SEARCH_FORMAT, NORMALIZATION, candidateShards, searchDocument, readPackedJSON} from './site-search-core.mjs?v=46';

let active = null;
function packedURL(metadata, manifestURL) {
  if (!/^(?:routing|shard)-[0-9a-f]{64}\.json\.gz$/.test(metadata.path)) throw new Error('Invalid search index path');
  return new URL(metadata.path, manifestURL);
}
self.onmessage = event => {
  if (event.data.type === 'cancel') { active?.abort(); return; }
  if (event.data.type !== 'search') return;
  active?.abort();
  const control = new AbortController(); active = control;
  const {id, query, manifestURL} = event.data;
  const post = message => { if (!control.signal.aborted) self.postMessage({id, ...message}); };
  (async () => {
    const response = await fetch(manifestURL, {signal: control.signal, cache: 'no-cache'});
    if (!response.ok) throw new Error('Search manifest HTTP ' + response.status);
    const manifest = await response.json();
    if (manifest.format !== SEARCH_FORMAT || manifest.normalization !== NORMALIZATION) throw new Error('Unsupported search index version');
    post({type: 'manifest', coverage: manifest.coverage});
    const routing = await readPackedJSON(packedURL(manifest.routing, manifestURL), manifest.routing, control.signal);
    const candidates = candidateShards(query, routing, manifest.shards.length);
    let processed = 0, documents = 0, matches = 0, bytes = manifest.routing.bytes;
    post({type: 'progress', processed, total: candidates.length, documents, matches, bytes});
    // The parts of the index are fetched a few at once and looked through in their order: one after another, a search of a hundred parts waited most of a minute for the network.
    const ahead = [];
    let requested = 0;
    const fetchAhead = () => {
      while (ahead.length < 8 && requested < candidates.length) {
        const metadata = manifest.shards[candidates[requested++]];
        if (!metadata) throw new Error('Invalid search shard');
        const reading = readPackedJSON(packedURL(metadata, manifestURL), metadata, control.signal);
        reading.catch(() => {});  // told where the part is awaited
        ahead.push({metadata, reading});
      }
    };
    while (processed < candidates.length) {
      fetchAhead();
      const {metadata, reading} = ahead.shift();
      const shard = await reading;
      bytes += metadata.bytes;
      if (shard.format !== 'lmx.site-search-shard.v1') throw new Error('Invalid search shard version');
      for (const document of shard.documents) {
        const result = await searchDocument(document, query, {cancelled: () => control.signal.aborted});
        documents++;
        if (result) { matches++; post({type: 'result', result}); }
        if (documents % 16 === 0) await new Promise(resolve => setTimeout(resolve, 0));
      }
      processed++;
      post({type: 'progress', processed, total: candidates.length, documents, matches, bytes});
    }
    post({type: 'complete', processed, total: candidates.length, documents, matches, bytes});
  })().catch(error => {
    if (error.name !== 'AbortError' && !control.signal.aborted) post({type: 'error', message: error.message});
  });
};
