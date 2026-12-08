/* Shared by the static index builder and browser worker. */
export const SEARCH_FORMAT = 'lmx.site-search.v1';
export const NORMALIZATION = 'javascript-lowercase-trim-query-v1';

export function normalizeQuery(value) { return String(value ?? '').trim().toLowerCase(); }
export function normalizeText(value) { return String(value).toLowerCase(); }

export function trigrams(value) {
  const result = new Set();
  let previous = [];
  for (const character of value) {
    previous.push(character);
    if (previous.length === 3) { result.add(previous.join('')); previous.shift(); }
  }
  return result;
}

export function candidateShards(query, routing, count) {
  const normalized = normalizeQuery(query);
  if (!normalized) return [];
  // indexOf also accepts an isolated UTF-16 surrogate that can match inside a
  // valid code point. Code-point trigrams cannot prove absence in that case.
  for (const character of normalized) {
    const code = character.charCodeAt(0);
    if (character.length === 1 && code >= 0xd800 && code <= 0xdfff)
      return Array.from({length: count}, (_, index) => index);
  }
  const grams = [...trigrams(normalized)];
  if (!grams.length) return Array.from({length: count}, (_, index) => index);
  const lists = grams.map(gram => routing[gram] || []).sort((a, b) => a.length - b.length);
  if (!lists[0].length) return [];
  let candidates = lists[0];
  for (const list of lists.slice(1)) {
    const membership = new Set(list);
    candidates = candidates.filter(index => membership.has(index));
    if (!candidates.length) break;
  }
  return candidates;
}

function originalOffset(text, offset, end) {
  let original = 0, normalized = 0;
  for (const character of text) {
    const width = character.toLowerCase().length;
    if (normalized + width > offset) return end ? original + character.length : original;
    normalized += width; original += character.length;
    if (normalized === offset) return original;
  }
  return text.length;
}

export async function searchDocument(document, query, {cancelled = () => false, yieldControl = () => new Promise(resolve => setTimeout(resolve, 0))} = {}) {
  const needle = normalizeQuery(query);
  if (!needle) return null;
  const haystack = normalizeText(document.text);
  let first = -1, count = 0, from = 0;
  for (;;) {
    if (cancelled()) throw new DOMException('Search cancelled', 'AbortError');
    const found = haystack.indexOf(needle, from);
    if (found < 0) break;
    if (first < 0) first = found;
    count++; from = found + needle.length;
    if (count % 8192 === 0) await yieldControl();
  }
  if (first < 0) return null;
  const sameLength = haystack.length === document.text.length;
  const start = sameLength ? first : originalOffset(document.text, first, false);
  const end = sameLength ? first + needle.length : originalOffset(document.text, first + needle.length, true);
  const sections = document.sections || [];
  let low = 0, high = sections.length;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    if (sections[middle][0] <= start) low = middle + 1; else high = middle;
  }
  const compact = value => value.replace(/\s+/g, ' ');
  return {
    path: document.path, title: document.title, language: document.language || '', kind: document.kind,
    matches: count, anchor: low ? sections[low - 1][1] : '',
    line: document.kind === 'source' ? 1 + (document.text.slice(0, start).match(/\r\n|\r|\n/g) || []).length : null,
    before: compact(document.text.slice(Math.max(0, start - 85), start)),
    match: compact(document.text.slice(start, end)), after: compact(document.text.slice(end, end + 145)),
  };
}

export function resultUrl(result, query, {htmlDir, language = 'en'}) {
  if (!result.path || result.path.startsWith('/') || result.path.split('/').some(part => part === '..' || part === '.'))
    throw new Error('Invalid search result document path');
  const url = new URL('read.html', htmlDir);
  url.searchParams.set('doc', result.path);
  url.searchParams.set('lang', result.language || language);
  url.searchParams.set('find', String(query).trim());
  url.hash = result.kind === 'source' ? 'line-' + result.line : result.anchor || '';
  return url;
}

export async function sha256(bytes) {
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest), value => value.toString(16).padStart(2, '0')).join('');
}

export async function readPackedJSON(url, metadata, signal, fetcher = fetch) {
  const response = await fetcher(url, {signal, cache: 'force-cache'});
  if (!response.ok) throw new Error('Search index HTTP ' + response.status);
  let bytes = new Uint8Array(await response.arrayBuffer());
  if (bytes[0] === 0x1f && bytes[1] === 0x8b) {
    if (await sha256(bytes) !== metadata.sha256) throw new Error('Search index checksum mismatch');
    if (typeof DecompressionStream === 'undefined') throw new Error('This browser cannot decompress the search index');
    bytes = new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  }
  // Some static hosts apply Content-Encoding and fetch decodes it before us.
  if (await sha256(bytes) !== metadata.raw_sha256) throw new Error('Search index content checksum mismatch');
  return JSON.parse(new TextDecoder().decode(bytes));
}
