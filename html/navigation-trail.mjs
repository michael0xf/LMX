/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
/** Explicit ancestor links carried by each URL. No browser-history or storage inference. */
import {parseRepositorySource} from './source-links.mjs';
import {COMPACT_CONTEXT_PREFIX, encodeTrailTuples, decodeTrailTuples,
  encodeArrivalTuple, decodeArrivalTuple, registeredCaption} from './navigation-context-codec.mjs?v=68';

export const NAVIGATION_TRAIL_PARAM = 'trail';
export const CURRENT_ARRIVAL_PARAM = 'arrival';
export const MAX_TRAIL_LENGTH = 65536;
const MAX_ARRIVAL_LENGTH = 8192;
const MAX_TITLE_LENGTH = 240;
const ENTRY_FILES = {
  index:'html/index.html', patterns:'html/patterns.html',
  examples:'html/examples.html', operators:'html/operators.html',
  language:'html/read.html', 'c-api':'html/read.html', agents:'html/read.html', microservice:'html/read.html',
  calculator:'html/read.html', player:'html/read.html', keyboard:'html/read.html',
  notes:'html/read.html', archives:'html/read.html', processes:'html/read.html',
  tools:'html/read.html', 'paint':'html/read.html', 'db-navigator':'html/read.html', 'ssh':'html/read.html',
  'ide':'html/read.html', 'math':'html/read.html', 'chat':'html/read.html',
  grammar:'html/read.html', semantics:'html/read.html', guide:'html/read.html', commander:'html/read.html',
};
const BOOK_FILES = {grammar:'LMX_grammar', semantics:'LMX_semantics', guide:'LMX_semantics_guide'};
const ROOTS = new Set(['index']);

export class NavigationTrailError extends Error {
  constructor(message = 'Invalid navigation context in this URL') {
    super(message); this.name = 'NavigationTrailError';
    this.messageRu = message.includes('too long')
      ? 'Цепочка страниц слишком длинная для URL.' : 'Не удалось прочитать цепочку страниц в ссылке.';
  }
}

function configuration(htmlDir) {
  const html = new URL(htmlDir);
  if (!/^https?:$/.test(html.protocol) || html.username || html.password)
    throw new TypeError('Invalid viewer directory');
  if (!html.pathname.endsWith('/')) html.pathname += '/';
  html.search = ''; html.hash = '';
  const site = new URL('../', html), paths = new Map();
  for (const [key, path] of Object.entries(ENTRY_FILES)) if (path !== "html/read.html")
    paths.set(new URL(path, site).pathname, key);
  paths.set(site.pathname, 'index');
  paths.set(new URL('index.html', site).pathname, 'index');
  // Catalog and introduction bookmarks, including old navigation trails, share one root.
  paths.set(html.pathname, 'index');
  paths.set(new URL('introduction.html', html).pathname, 'index');
  paths.set(new URL('catalog.html', html).pathname, 'index');
  paths.set(new URL('read.html', html).pathname, 'reader');
  return {html, site, paths};
}

function viewerUrl(value, config, base = config.site) {
  try {
    const text = String(value);
    // A backslash is meaningful text in LMX captions carried by the query.
    // It must still never be treated as a routing/path separator.
    if (/[\u0000-\u001f\u007f]/.test(text) || /\\/.test(text.split(/[?#]/, 1)[0])) return null;
    const url = new URL(value, base);
    return url.origin === config.site.origin && !url.username && !url.password
      && config.paths.has(url.pathname) ? url : null;
  } catch { return null; }
}

function edition(url, fallback) {
  const value = url.searchParams.get('lang');
  return value === 'en' || value === 'ru' ? value : fallback === 'ru' ? 'ru' : 'en';
}

function entryReference(key, language, config) {
  const url = new URL(ENTRY_FILES[key], config.site);
  if (ENTRY_FILES[key] === 'html/read.html') url.searchParams.set('doc', key);
  url.searchParams.set('lang', language);
  return {ref:url.pathname.slice(config.site.pathname.length) + url.search,
    identity:'entry:' + key, fixedRoot:ROOTS.has(key)};
}

function knownSourceEntry(path) {
  const catalog = /^html\/(?:catalog|introduction)\.(en|ru)\.md$/.exec(path);
  if (catalog) return {key:'index', language:catalog[1]};
  for (const key of Object.keys(ENTRY_FILES)) {
    const names = BOOK_FILES[key] ? ['html/' + BOOK_FILES[key], 'docs/spec/' + BOOK_FILES[key]] : ['html/' + key];
    for (const name of names) for (const language of ['en', 'ru'])
      if (path === name + '.' + language + '.md') return {key, language};
  }
  return null;
}

function bilingualIdentity(path, patternDocuments) {
  if (/^docs\/core_catalog\/bindings\/help\/[^/]+(?:\.ru)?\.md$/.test(path)) return path.replace(/\.ru\.md$/, '.md');
  const prefix = 'docs/spec/patterns/';
  if (path.startsWith(prefix)) {
    const relative = path.slice(prefix.length), base = relative.replace(/\.en\.md$/, '.md');
    if (patternDocuments && (patternDocuments.has?.(base) || Array.isArray(patternDocuments) && patternDocuments.includes(base)))
      return prefix + base;
  }
  // The reader's ordinary language switch pairs explicit .en/.ru Markdown
  // editions. Keep that pair distinct from an unrelated unsuffixed document.
  if (/\.(en|ru)\.md$/.test(path)) return 'language-pair:' + path.replace(/\.(en|ru)\.md$/, '.md');
  return path;
}

/** A clean, addressable viewer ref and its position/language-independent identity. */
export function canonicalViewerReference(value, {htmlDir, language, patternDocuments} = {}) {
  const config = configuration(htmlDir), url = viewerUrl(value, config);
  if (!url) return null;
  let key = config.paths.get(url.pathname), lang = edition(url, language);
  if (key !== 'reader') {
    if (url.searchParams.has('ref')) return null;
    return entryReference(key, lang, config);
  }
  const docs = url.searchParams.getAll('doc'), refs = url.searchParams.getAll('ref');
  if (docs.length !== 1 || !docs[0] || refs.length > 1) return null;
  const doc = docs[0];
  if (!refs.length && ['catalog', 'introduction', 'intro'].includes(doc)) return entryReference('index', lang, config);
  if (!refs.length && Object.hasOwn(ENTRY_FILES, doc)) return entryReference(doc, lang, config);
  if (!refs.length && doc === 'search') {
    const query = url.searchParams.get('q') || '';
    const clean = new URL('read.html', config.html);
    clean.searchParams.set('doc', 'search'); clean.searchParams.set('q', query); clean.searchParams.set('lang', lang);
    // The search UI reveals results in batches of 50. Preserve its valid shown
    // limit so restoring a later screen has enough rows before scrolling.
    const shown = url.searchParams.get('shown') || '';
    const limit = /^[1-9]\d*$/.test(shown) ? Number(shown) : NaN;
    if (Number.isSafeInteger(limit) && limit > 50 && limit % 50 === 0) clean.searchParams.set('shown', String(limit));
    return {ref:clean.pathname.slice(config.site.pathname.length) + clean.search,
      identity:'search:' + query.trim().toLowerCase(), fixedRoot:false};
  }
  let source;
  try {
    const legacy = /^(?:index|introduction|catalog|language|c-api|agents|microservice|tools|calculator|player|keyboard|notes|archives|processes|paint|db-navigator|ssh|ide|math|chat|patterns|examples|operators|commander|LMX_semantics|LMX_grammar|LMX_semantics_guide)\.(?:en|ru)\.md$/i.test(doc);
    source = /^(?:\.{1,2}\/|\/|[a-z][a-z0-9+.-]*:)/i.test(doc) || !refs.length && (doc.startsWith('operators/') || legacy)
      ? new URL(doc, config.html) : new URL(doc, config.site);
  } catch { return null; }
  const reference = parseRepositorySource(source, {siteUrl:config.site, revision:refs[0]});
  if (!reference) return null;
  if (!reference.revision) {
    const known = knownSourceEntry(reference.path);
    if (known) return entryReference(known.key, known.language, config);
  }
  const clean = new URL('read.html', config.html);
  clean.searchParams.set('doc', reference.path); clean.searchParams.set('lang', lang);
  if (reference.revision) clean.searchParams.set('ref', reference.revision);
  const path = reference.revision ? reference.path : bilingualIdentity(reference.path, patternDocuments);
  return {ref:clean.pathname.slice(config.site.pathname.length) + clean.search,
    fileName:/\.md$/i.test(reference.path) ? null : reference.path.split('/').pop(),
    identity:'document:' + path + (reference.revision ? '@' + reference.revision : ''), fixedRoot:false};
}

function position(value) {
  if (typeof value !== 'string' || value.length > 1536) throw new NavigationTrailError();
  let result = value.replace(/^#/, '');
  try { result = decodeURIComponent(result); } catch { throw new NavigationTrailError(); }
  if (!result) return '';
  if (!/^[\p{L}\p{N}_-]{1,512}$/u.test(result)) throw new NavigationTrailError();
  if (/^(?:page|line)-\d/.test(result)) {
    if (!/^(?:page-[1-9]\d*(?:-line-[1-9]\d*)?|line-[1-9]\d*)$/.test(result)
        || result.match(/\d+/g).some(number => !Number.isSafeInteger(Number(number)))) throw new NavigationTrailError();
  }
  return result;
}

function title(value, fallback) {
  const clean = item => String(item || '').replace(/[\u0000-\u001f\u007f]/g, ' ').replace(/\s+/gu, ' ').trim();
  const normalized = clean(value) || clean(fallback) || 'Document';
  const characters = [...normalized];
  return characters.length <= MAX_TITLE_LENGTH ? normalized : characters.slice(0, MAX_TITLE_LENGTH - 1).join('') + '…';
}

function base64url(bytes) {
  let binary = '';
  for (let offset = 0; offset < bytes.length; offset += 8192)
    binary += String.fromCharCode(...bytes.subarray(offset, offset + 8192));
  return btoa(binary).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

function decode(value) {
  try {
    const bytes = Uint8Array.from(atob(value.replace(/-/g, '+').replace(/_/g, '/')), character => character.charCodeAt(0));
    if (base64url(bytes) !== value) throw new Error('Noncanonical base64url');
    return JSON.parse(new TextDecoder('utf-8', {fatal:true}).decode(bytes));
  } catch { throw new NavigationTrailError(); }
}

function contextTuple(value, arrival = false) {
  if (value.startsWith(COMPACT_CONTEXT_PREFIX)) {
    try { return arrival ? decodeArrivalTuple(value) : decodeTrailTuples(value); }
    catch (error) { throw new NavigationTrailError(error instanceof RangeError ? error.message : undefined); }
  }
  if (!/^[A-Za-z0-9_-]+$/.test(value)) throw new NavigationTrailError();
  return decode(value);
}

/** Keep the compact context readable without exposing query or hash delimiters. */
function navigationHref(url) {
  return url.href.replace(/([?&](?:trail|arrival)=)([^&]*)/g, (match, prefix, value) =>
    prefix + value.replace(/(?:%[0-9A-F]{2})+/gi, token => {
      // URLSearchParams owns the single outer encoding layer. Restore printable
      // characters in the href, keeping its actual query delimiters escaped.
      // Browsers may percent-encode Unicode again when serializing a copied URL.
      const decoded = decodeURIComponent(token);
      return [...decoded].map(character => /^[\p{L}\p{N}\p{M}\p{P}\p{S}]$/u.test(character)
        && !/[&#+%"'<>]/.test(character) ? character
        : [...new TextEncoder().encode(character)].map(byte => '%' + byte.toString(16).toUpperCase().padStart(2, '0')).join(''))
        .join('');
    }))
    .replace(/([?&](?:doc|ref)=)([^&]*)/g, (match, prefix, value) => prefix + value.replace(/%2F/gi, '/'));
}

function readArrival(url) {
  const values = url.searchParams.getAll(CURRENT_ARRIVAL_PARAM);
  if (!values.length) return null;
  const value = values[0];
  if (values.length !== 1 || !value || value.length > MAX_ARRIVAL_LENGTH)
    throw new NavigationTrailError();
  const tuple = contextTuple(value, true);
  if (!Array.isArray(tuple) || tuple.length !== 2 || tuple.some(item => typeof item !== 'string')
      || !tuple[0] || [...tuple[0]].length > MAX_TITLE_LENGTH || /[\u0000-\u001f\u007f]/.test(tuple[0])
      || tuple[1].startsWith('#')) throw new NavigationTrailError();
  return {title:tuple[0], position:position(tuple[1])};
}

function putArrival(url, arrival) {
  if (arrival) url.searchParams.set(CURRENT_ARRIVAL_PARAM,
    encodeArrivalTuple([arrival.title, arrival.position]));
  else url.searchParams.delete(CURRENT_ARRIVAL_PARAM);
  return url;
}

// A source file owns its panel title. Keep custom captions on documents
// without a registered name, and never change the saved arrival position.
function panelTitle(target, label) {
  return title(target.fileName || registeredCaption(target.ref, label) || label, target.ref);
}

function destinationArrival(destination, target, options) {
  const label = String(options.destinationTitle || '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim();
  const arrival = label ? {title:label, position:position(destination.hash)} : readArrival(destination);
  if (arrival) arrival.title = panelTitle(target, arrival.title);
  return arrival;
}

function encode(entries) {
  let value;
  try { value = encodeTrailTuples(entries.map(entry => [entry.ref, entry.position, entry.title])); }
  catch (error) { throw new NavigationTrailError(error instanceof RangeError ? error.message : undefined); }
  if (value.length > MAX_TRAIL_LENGTH) throw new NavigationTrailError('Navigation context is too long for a URL');
  return value;
}

function putTrail(url, entries) {
  url.searchParams.delete('operators-return');
  if (entries.length) url.searchParams.set(NAVIGATION_TRAIL_PARAM, encode(entries));
  else url.searchParams.delete(NAVIGATION_TRAIL_PARAM);
  return url;
}

/** Invalid payloads are reported; no history is inferred or silently pruned. */
export function readNavigationTrail(currentUrl, options = {}) {
  const config = configuration(options.htmlDir), current = viewerUrl(currentUrl, config);
  if (!current) return [];
  const currentRef = canonicalViewerReference(current, options);
  if (currentRef?.fixedRoot) return [];
  const values = current.searchParams.getAll(NAVIGATION_TRAIL_PARAM);
  if (!values.length) return [];
  const value = values[0];
  if (values.length !== 1 || !value || value.length > MAX_TRAIL_LENGTH)
    throw new NavigationTrailError(value?.length > MAX_TRAIL_LENGTH ? 'Navigation context is too long for a URL' : undefined);
  const tuples = contextTuple(value);
  if (!Array.isArray(tuples)) throw new NavigationTrailError();
  const entries = [], identities = new Set();
  for (const tuple of tuples) {
    if (!Array.isArray(tuple) || tuple.length !== 3 || tuple.some(item => typeof item !== 'string')
        || tuple[0].startsWith('/') || /^[a-z][a-z0-9+.-]*:/i.test(tuple[0]) || tuple[1].startsWith('#')
        || !tuple[2] || [...tuple[2]].length > MAX_TITLE_LENGTH || /[\u0000-\u001f\u007f]/.test(tuple[2])) throw new NavigationTrailError();
    const ref = canonicalViewerReference(tuple[0], options);
    // The index bookmark is the one hidden fixed entry, allowed only at
    // the beginning. Dynamic ancestors after it retain their ordinary prefix.
    if (!ref || ref.fixedRoot && entries.length !== 0 || ref.identity === currentRef?.identity || identities.has(ref.identity))
      throw new NavigationTrailError();
    identities.add(ref.identity);
    entries.push({...ref, position:position(tuple[1]), title:tuple[2]});
  }
  return entries;
}

/** Preserve the destination's own query/hash; only the explicit trail is changed. */
export function withNavigationTrail(href, options = {}) {
  const original = String(href ?? '');
  if (!original || original.trimStart().startsWith('#')) return original;
  const config = configuration(options.htmlDir), current = viewerUrl(options.currentUrl, config);
  const destination = viewerUrl(original, config, current || config.site);
  if (!destination) return original;
  const target = canonicalViewerReference(destination, options);
  if (!target) return original;
  const from = current && canonicalViewerReference(current, options);
  // The index is an explicit safe exit even from malformed context.
  // Rewrite legacy catalog/root aliases so no link points to a removed asset;
  // keep the ordinary destination's explicit position and nonrouting query.
  if (target.fixedRoot) {
    const landing = new URL(target.ref, config.site);
    for (const [key, value] of destination.searchParams)
      if (!['doc', 'lang', 'ref', NAVIGATION_TRAIL_PARAM, CURRENT_ARRIVAL_PARAM, 'operators-return'].includes(key)) landing.searchParams.append(key, value);
    landing.hash = destination.hash;
    const arrival = from?.identity === target.identity ? readArrival(current) : destinationArrival(destination, target, options);
    return navigationHref(putArrival(landing, arrival));
  }
  if (!current) return original;
  const currentArrival = readArrival(current);
  let trail = from?.fixedRoot ? [] : readNavigationTrail(current, options);
  const ancestor = trail.findIndex(entry => entry.identity === target.identity);
  if (ancestor >= 0) trail = trail.slice(0, ancestor);
  else if (from && from.identity !== target.identity && options.addressableCurrent !== false)
    trail.push({...from, position:position(options.positionHash ?? current.hash), title:currentArrival?.title || title(options.title, from.ref)});
  const arrival = from?.identity === target.identity ? currentArrival : destinationArrival(destination, target, options);
  return navigationHref(putArrival(putTrail(destination, trail), arrival));
}

/** Each ancestor link contains precisely the prefix before that ancestor. */
export function ancestorLinks(currentUrl, options = {}) {
  const config = configuration(options.htmlDir), trail = readNavigationTrail(currentUrl, options);
  return trail.flatMap((entry, index) => {
    if (entry.fixedRoot) return [];
    const destination = putTrail(new URL(entry.ref, config.site), trail.slice(0, index));
    destination.hash = entry.position;
    putArrival(destination, entry);
    return [{title:entry.title, href:navigationHref(destination)}];
  });
}

/** Persist a direct entry's original title/anchor once its real title is loaded. */
export function initializeCurrentArrival(currentUrl, options = {}) {
  const config = configuration(options.htmlDir), current = viewerUrl(currentUrl, config);
  const from = current && canonicalViewerReference(current, options);
  if (!from || options.addressableCurrent === false) return String(currentUrl);
  const arrival = readArrival(current) || {title:title(options.title, from.ref),
    position:position(options.initialHash ?? current.hash)};
  // Compact old shared links too, including the captions of earlier pages.
  arrival.title = panelTitle(from, arrival.title);
  const trail = readNavigationTrail(current, options);
  for (const entry of trail) entry.title = panelTitle(entry, entry.title);
  return navigationHref(putArrival(putTrail(current, trail), arrival));
}

/** The final document link stays at its original arrival, even after scrolling. */
export function currentPageLink(currentUrl, options = {}) {
  const config = configuration(options.htmlDir), current = viewerUrl(currentUrl, config);
  const from = current && canonicalViewerReference(current, options);
  if (!from || from.fixedRoot || options.addressableCurrent === false) return null;
  const arrival = readArrival(current) || {title:title(options.title, from.ref),
    position:position(options.initialHash ?? current.hash)};
  const destination = putTrail(new URL(from.ref, config.site), readNavigationTrail(current, options));
  // A search-result arrival can include a literal find query as well as its
  // section anchor. It belongs to the current link, never to ancestor refs.
  if (current.searchParams.has('find')) destination.searchParams.set('find', current.searchParams.get('find'));
  destination.hash = arrival.position;
  putArrival(destination, arrival);
  return {title:arrival.title, href:navigationHref(destination), current:true};
}

/** Revisit the saved departure or jump to the document list, independently of paragraph counts. */
export function projectDocumentsLink(currentUrl, options = {}) {
  const config = configuration(options.htmlDir), current = viewerUrl(currentUrl, config);
  const from = current && canonicalViewerReference(current, options);
  const bookmark = from?.fixedRoot ? from : readNavigationTrail(currentUrl, options).find(entry => entry.fixedRoot);
  const fallback = entryReference('index', edition(current || new URL(config.html), options.language), config);
  const destination = new URL((bookmark || fallback).ref, config.site);
  destination.hash = bookmark?.position || 'project-documents';
  return destination.href;
}
