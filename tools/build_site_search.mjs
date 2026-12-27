#!/usr/bin/env node
/** Static full-text index; uses the same vendored Markdown parser as the reader. */
import {readFile, writeFile, mkdir, rename, unlink, readdir} from 'node:fs/promises';
import {createRequire} from 'node:module';
import {createHash} from 'node:crypto';
import {gzipSync, gunzipSync} from 'node:zlib';
import {resolve, join, relative, dirname} from 'node:path';
import {pathToFileURL} from 'node:url';
import {SEARCH_FORMAT, NORMALIZATION, normalizeText, trigrams} from '../html/site-search-core.mjs';
import {isRepositoryTextPath} from '../html/source-links.mjs';
import {installDetailsBlocks} from '../html/markdown-details.mjs';

const require = createRequire(import.meta.url);
const MarkdownIt = require('../html/vendor/markdown-it.min.js');
const digest = value => createHash('sha256').update(value).digest('hex');
const json = value => Buffer.from(JSON.stringify(value) + '\n');
const GENERATED = /^(?:shard|routing)-[0-9a-f]{64}\.json\.gz$/;
// Publication policy is checked as a control input. Its actual path/byte changes
// invalidate the affected buckets; only text-transforming code invalidates all.
export const PRODUCERS = ['tools/build_site_search.mjs',
  'html/site-search-core.mjs', 'html/markdown-details.mjs', 'html/vendor/markdown-it.min.js'];
const CONTROLS = ['html/source-links.mjs'];

function checkReaderPaths(paths) {
  for (const path of paths) if (!isRepositoryTextPath(path))
    throw new Error('Published text has no reader route: ' + path);
}

function markdownParser() {
  const parser = new MarkdownIt({html: false});
  installDetailsBlocks(parser);
  // Keep this token-aware rule in parity with reader.installBorderedTables.
  // Fenced pipe literals and standalone separator-like prose are not tables.
  parser.core.ruler.after('block', 'lmx_bordered_tables', state => {
    const tokens = state.tokens;
    for (let i = 3; i < tokens.length; i++) {
      const table = tokens[i], before = tokens.slice(i - 3, i);
      if (table.type !== 'table_open' || before[0].type !== 'paragraph_open'
          || before[1].type !== 'inline' || before[2].type !== 'paragraph_close'
          || before[0].level !== table.level || before[0].map?.[1] !== table.map?.[0]) continue;
      const border = /^\s*\|((?:\s*:?-{3,}:?\s*\|)+)\s*$/.exec(before[1].content);
      if (!border) continue;
      const borderCells = border[1].split('|').slice(0, -1).map(value => value.trim());
      let end = i + 1;
      while (end < tokens.length && tokens[end].type !== 'table_close') end++;
      if (end === tokens.length) continue;
      if (tokens.slice(i + 1, end).filter(token => token.type === 'th_open').length !== borderCells.length) continue;
      let rowStart = end - 1;
      while (rowStart > i && tokens[rowStart].type !== 'tr_open') rowStart--;
      const lastRow = tokens.slice(rowStart, end);
      const cells = lastRow.filter(token => token.type === 'inline').map(token => token.content.trim());
      if (lastRow.some(token => token.type === 'td_open') && cells.length === borderCells.length
          && cells.every((value, index) => value === borderCells[index])) {
        const rowEnd = tokens.findIndex((token, index) => index > rowStart && token.type === 'tr_close');
        if (rowEnd > rowStart) tokens.splice(rowStart, rowEnd - rowStart + 1);
      }
      tokens.splice(i - 3, 3); i -= 3;
    }
  });
  for (const [name, pattern] of [
    ['lmx_anchor', /^<a (?:id|name)=["']([\w.-]+)["']><\/a>/i],
    ['lmx_minimum', /^<span style="color:#176233"><u>(\d+)<\/u><\/span>/],
  ]) parser.inline.ruler.before('html_inline', name, (state, silent) => {
    if (state.src[state.pos] !== '<') return false;
    const match = pattern.exec(state.src.slice(state.pos));
    if (!match) return false;
    if (!silent) { const token = state.push(name, 'span', 0); token.content = match[1]; }
    state.pos += match[0].length; return true;
  });
  return parser;
}
const parser = markdownParser();

function inlineText(tokens) {
  let result = '';
  for (const token of tokens || []) {
    if (['text', 'code_inline', 'lmx_minimum'].includes(token.type)) result += token.content;
    else if (token.type === 'softbreak' || token.type === 'hardbreak') result += '\n';
    // Image alt text is not DOM text in the reader and cannot be selected by find.
  }
  return result;
}

export function markdownDocument(path, source) {
  const tokens = parser.parse(source, {});
  const used = new Set();
  for (const token of tokens) for (const child of token.children || [])
    if (child.type === 'lmx_anchor') used.add('md-' + child.content);
  const headings = new Map();
  for (let i = 0; i < tokens.length; i++) if (tokens[i].type === 'heading_open') {
    const text = inlineText(tokens[i + 1]?.children);
    const slug = text.trim().toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, '').replace(/\s+/g, '-');
    let id = 'md-' + slug;
    for (let suffix = 1; used.has(id); suffix++) id = 'md-' + slug + '-' + suffix;
    used.add(id); headings.set(i + 1, {anchor: id.slice(3), level: Number(tokens[i].tag.slice(1)), text});
  }
  const parts = [], sections = [];
  let length = 0, current = '', explicit = '', pendingExplicit = false, explicitLevel = 1, headingLevel = 1, title = '';
  const anchor = value => {
    current = value;
    if (!sections.length || sections.at(-1)[1] !== value) sections.push([length, value]);
  };
  const append = text => { if (text) { parts.push(text); length += text.length; } };
  for (let i = 0; i < tokens.length; i++) {
    const token = tokens[i];
    if (token.type === 'inline') {
      const heading = headings.get(i);
      if (heading) {
        if (pendingExplicit) { explicitLevel = heading.level; anchor(explicit); }
        else if (explicit && heading.level > explicitLevel) anchor(explicit);
        else { explicit = ''; anchor(heading.anchor); }
        headingLevel = heading.level; pendingExplicit = false;
        if (!title && heading.level === 1) title = heading.text;
      }
      let run = [];
      const flush = () => {
        const text = inlineText(run); run = [];
        if (text.trim()) pendingExplicit = false;
        append(text);
      };
      for (const child of token.children || []) {
        if (child.type === 'lmx_anchor') {
          flush(); explicit = child.content; explicitLevel = headingLevel; pendingExplicit = true; anchor(explicit);
        } else run.push(child);
      }
      flush(); append('\n');
    } else if (token.type === 'fence' || token.type === 'code_block') {
      append(token.content); if (!token.content.endsWith('\n')) append('\n'); pendingExplicit = false;
    }
  }
  return {path, kind: 'markdown', title: title || path, text: parts.join(''), sections};
}

function documentLanguage(path) {
  if (/\.ru\.md$/i.test(path)) return 'ru';
  if (/\.en\.md$/i.test(path)) return 'en';
  if (path.startsWith('docs/core_catalog/bindings/help/') && /\.md$/i.test(path)) return 'en';
  if (path.startsWith('docs/spec/patterns/') && /\.md$/i.test(path)) return 'ru';
  return '';
}

export async function documentRecord(root, path) {
  const bytes = await readFile(join(root, path));
  // Response.text() uses UTF-8 with replacement and removes an initial BOM.
  const text = new TextDecoder().decode(bytes);
  const record = /\.md$/i.test(path) ? markdownDocument(path, text)
    : {path, kind: 'source', title: path.split('/').at(-1), text, sections: []};
  record.language = documentLanguage(path);
  return {record, input: {path, bytes: bytes.length, sha256: digest(bytes)}};
}

export async function inventory(root, directories) {
  const names = [];
  async function visit(path) {
    for (const entry of await readdir(join(root, path), {withFileTypes: true})) {
      const name = path ? path + '/' + entry.name : entry.name;
      if (name === 'html/search-index' || entry.name === '.DS_Store') continue;
      if (entry.isDirectory()) await visit(name);
      else if (entry.isFile()) names.push(name);
    }
  }
  for (const directory of directories) await visit(directory);
  names.sort(); return {directories, sha256: digest(json(names)), files: names.length};
}

async function writeChanged(path, content, written) {
  try { if ((await readFile(path)).equals(content)) return; } catch (error) { if (error.code !== 'ENOENT') throw error; }
  await mkdir(dirname(path), {recursive: true});
  const temporary = path + '.pending';
  await writeFile(temporary, content); await rename(temporary, path); written.push(path);
}

// A staged site can contain generated documents but omit the checkout's build tools.
export async function buildIndex({root, controlRoot = root, output, paths, exclusions = [], controls = CONTROLS,
  inventoryDirectories = ['html', 'docs/core_catalog/bindings'], producers = PRODUCERS, buckets = 256}) {
  root = resolve(root); controlRoot = resolve(controlRoot); output = resolve(output);
  if (!Number.isInteger(buckets) || buckets < 1 || buckets > 256) throw new Error('Invalid search bucket count');
  checkReaderPaths(paths);
  const written = [], shards = [], routing = Object.create(null), inputs = [], languages = {}, kinds = {};
  let previous;
  try { previous = JSON.parse(await readFile(join(output, 'manifest.json'), 'utf8')); } catch (error) { if (error.code !== 'ENOENT') throw error; }
  const controlInputs = [];
  for (const path of [...new Set([...controls, ...producers])].sort()) {
    const bytes = await readFile(join(controlRoot, path)); controlInputs.push({path, bytes: bytes.length, sha256: digest(bytes)});
  }
  const producerHash = digest(json(controlInputs.filter(input => producers.includes(input.path))));
  const partitions = Array.from({length: buckets}, () => []);
  for (const path of [...new Set(paths)].sort()) {
    const bytes = await readFile(join(root, path));
    const input = {path, bytes: bytes.length, sha256: digest(bytes)};
    inputs.push(input); partitions[parseInt(digest(path).slice(0, 2), 16) % buckets].push(input);
  }
  const compatible = previous?.format === SEARCH_FORMAT && previous.normalization === NORMALIZATION
    && previous.partition === 'sha256-path-byte-v1' && previous.shards.length === buckets && previous.producers_sha256 === producerHash;
  let previousRouting = {};
  if (compatible) {
    const compressed = await readFile(join(output, previous.routing.path));
    if (digest(compressed) !== previous.routing.sha256) throw new Error('Previous routing checksum mismatch');
    previousRouting = JSON.parse(gunzipSync(compressed));
  }
  const reused = new Set();
  let textBytes = 0;
  async function packed(prefix, value) {
    const raw = json(value), zipped = gzipSync(raw, {level: 9, mtime: 0});
    const sha256 = digest(zipped), path = prefix + '-' + sha256 + '.json.gz';
    await writeChanged(join(output, path), zipped, written);
    return {path, sha256, raw_sha256: digest(raw), bytes: zipped.length, raw_bytes: raw.length};
  }
  for (let index = 0; index < buckets; index++) {
    const inputHash = digest(json(partitions[index]));
    const old = compatible ? previous.shards[index] : null;
    if (old?.inputs_sha256 === inputHash && old.bucket === index && GENERATED.test(old.path)) {
      if (digest(await readFile(join(output, old.path))) !== old.sha256) throw new Error('Previous shard checksum mismatch');
      shards.push(old); reused.add(index);
    } else {
      const documents = [], grams = new Set(), counts = {text_bytes: 0, languages: {}, kinds: {}};
      for (const input of partitions[index]) {
        const {record, input: observed} = await documentRecord(root, input.path);
        if (observed.sha256 !== input.sha256) throw new Error('Search input changed during generation: ' + input.path);
        documents.push(record); counts.text_bytes += Buffer.byteLength(record.text);
        counts.languages[record.language || 'neutral'] = (counts.languages[record.language || 'neutral'] || 0) + 1;
        counts.kinds[record.kind] = (counts.kinds[record.kind] || 0) + 1;
        for (const gram of trigrams(normalizeText(record.text))) grams.add(gram);
      }
      const part = await packed('shard', {format: 'lmx.site-search-shard.v1', bucket: index, documents});
      shards.push({...part, bucket: index, documents: documents.length, inputs_sha256: inputHash, ...counts});
      for (const gram of grams) (routing[gram] ||= []).push(index);
    }
    const part = shards.at(-1); textBytes += part.text_bytes;
    for (const [key, value] of Object.entries(part.languages)) languages[key] = (languages[key] || 0) + value;
    for (const [key, value] of Object.entries(part.kinds)) kinds[key] = (kinds[key] || 0) + value;
  }
  for (const [gram, indices] of Object.entries(previousRouting)) {
    const keep = indices.filter(index => reused.has(index));
    if (keep.length) (routing[gram] ||= []).push(...keep);
  }
  for (const indices of Object.values(routing)) indices.sort((a, b) => a - b);
  const packedRouting = await packed('routing', Object.fromEntries(Object.entries(routing).sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)));
  const listing = await inventory(root, inventoryDirectories);
  const manifest = {format: SEARCH_FORMAT, normalization: NORMALIZATION,
    partition: 'sha256-path-byte-v1', producers_sha256: producerHash,
    coverage: {documents: inputs.length, source_bytes: inputs.reduce((n, file) => n + file.bytes, 0), text_bytes: textBytes,
      kinds, languages, excluded_files: exclusions.length, exclusions},
    inputs, control_inputs: controlInputs, inventory: listing,
    inputs_sha256: digest(json({inputs, controls: controlInputs, inventory: listing})),
    routing: packedRouting, shards};
  await writeChanged(join(output, 'manifest.json'), json(manifest), written);
  const keep = new Set([packedRouting.path, ...shards.map(part => part.path)]), removed = [];
  if (previous?.format === SEARCH_FORMAT) for (const old of [previous.routing, ...previous.shards]) {
    if (!old || !GENERATED.test(old.path) || keep.has(old.path)) continue;
    const path = join(output, old.path);
    try {
      if (digest(await readFile(path)) !== old.sha256) throw new Error('Refusing to remove modified old index part: ' + old.path);
      await unlink(path); removed.push(old.path);
    } catch (error) { if (error.code !== 'ENOENT') throw error; }
  }
  return {result: 'PASS', documents: inputs.length, source_bytes: manifest.coverage.source_bytes, text_bytes: textBytes,
    compressed_bytes: packedRouting.bytes + shards.reduce((n, part) => n + part.bytes, 0), manifest_bytes: json(manifest).length,
    shards: shards.length, reused_shards: reused.size, routing_bytes: packedRouting.bytes, manifest_sha256: digest(json(manifest)),
    inputs_sha256: manifest.inputs_sha256, written: written.map(path => relative(root, path)), removed};
}

export async function checkIndex({root, controlRoot = root, output, paths}) {
  root = resolve(root); controlRoot = resolve(controlRoot); output = resolve(output);
  const bytes = await readFile(join(output, 'manifest.json'));
  const manifest = JSON.parse(bytes);
  if (manifest.format !== SEARCH_FORMAT || manifest.normalization !== NORMALIZATION) throw new Error('Unsupported search index version');
  checkReaderPaths(paths || manifest.inputs.map(input => input.path));
  const changed = [];
  if (paths && JSON.stringify([...new Set(paths)].sort()) !== JSON.stringify(manifest.inputs.map(input => input.path)))
    changed.push('published text document inventory');
  for (const [base, entries] of [[root, manifest.inputs], [controlRoot, manifest.control_inputs]]) {
    for (const entry of entries) {
      try { if (digest(await readFile(join(base, entry.path))) !== entry.sha256) changed.push(entry.path); }
      catch (error) { if (error.code === 'ENOENT') changed.push(entry.path); else throw error; }
    }
  }
  const listing = await inventory(root, manifest.inventory.directories);
  if (listing.sha256 !== manifest.inventory.sha256) changed.push('publication file inventory');
  for (const part of [manifest.routing, ...manifest.shards]) {
    if (!GENERATED.test(part.path) || digest(await readFile(join(output, part.path))) !== part.sha256) changed.push(part.path);
  }
  if (changed.length) throw new Error('Search index is stale: ' + changed.join(', '));
  return {result: 'PASS', documents: manifest.inputs.length, shards: manifest.shards.length,
    manifest_sha256: digest(bytes), inputs_sha256: manifest.inputs_sha256, verification: 'INPUT_AND_OUTPUT_HASHES_NO_DOCUMENT_REPARSE'};
}

async function main() {
  const args = process.argv.slice(2);
  const value = name => { const index = args.indexOf(name); return index < 0 ? null : args[index + 1]; };
  const root = resolve(value('--root') || '.'), output = resolve(value('--output') || join(root, 'html/search-index'));
  const controlRoot = value('--control-root') || undefined;
  const inputs = value('--inputs') ? JSON.parse(await readFile(value('--inputs'), 'utf8')) : {};
  const result = args.includes('--check') ? await checkIndex({root, controlRoot, output, paths: inputs.paths})
    : await buildIndex({root, output, ...inputs, controlRoot});
  const report = value('--report'); if (report) { await mkdir(dirname(report), {recursive: true}); await writeFile(report, json(result)); }
  console.log(JSON.stringify(result));
}
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href)
  main().catch(error => { console.error(error.stack); process.exitCode = 1; });
