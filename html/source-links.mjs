/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
/** Repository source links and revision-preserving text retrieval. No source execution. */
const REPOSITORY = "michael0xf/LMX";
const FORMAT = "lmx.source-files.v1";
const COMMIT = /^[0-9a-f]{40}$/i;
const SHA256 = /^[0-9a-f]{64}$/i;
const TEXT_EXTENSIONS = new Set([
  "md", "txt", "lmx", "lm1", "lm2", "lm3", "c", "h", "inc", "inl", "cc", "cpp", "cxx", "hh", "hpp", "hxx", "c++", "h++",
  "cs", "erl", "hrl", "go", "hs", "lhs", "java", "js", "mjs", "cjs", "jsx", "json", "jsonl", "jl", "lisp", "cl", "lsp",
  "pl", "pm", "py", "py3", "rs", "scala", "sc", "sh", "bash", "zsh", "ts", "mts", "cts", "tsx", "ebnf", "bnf",
  "css", "html", "htm", "xml", "yaml", "yml", "toml", "ini", "cfg", "csv", "tsv", "sql", "cmake", "proto",
  "log", "sha256", "list", "patch", "cabal", "build", "def", "defines", "sources", "pub",
  "expect", "map",
  "dart", "kt", "lua", "php", "ps1", "rb", "swift", "vb", "zig",
]);
// Published build helpers and vendor notices without a usual text extension.
// This only admits literal display; none of these files are executed.
const TEXT_BASENAMES = new Set([
  "cabal.project", "read.me", "config.guess", "config.sub", "configure", "compile", "missing",
  "libhydrogen_license", "strobe_license", "tcl_license_terms", "bsd-3-clause", "bsd-license",
  "third_party_notices", "bzip2_license", "stb_image_resize_license", "stb_sprintf_license",
]);
const indexCaches = new WeakMap();

function directoryUrl(value) {
  const url = new URL(value);
  if (!/^https?:$/.test(url.protocol) || url.username || url.password) throw new TypeError("Invalid project site URL");
  if (!url.pathname.endsWith("/")) url.pathname += "/";
  url.search = "";
  url.hash = "";
  return url;
}

function validPath(path) {
  return typeof path === "string" && path.length > 0 && !/[\\\u0000-\u001f\u007f]/.test(path)
    && !/%(?:2e|2f|5c|00)/i.test(path)
    && path.split("/").every(part => part && part !== "." && part !== "..");
}

function pathParts(pathname) {
  try {
    const parts = pathname.replace(/^\//, "").split("/").map(decodeURIComponent);
    if (parts.some(part => /[/\\\u0000-\u001f\u007f]/.test(part))) return null;
    return parts;
  } catch { return null; }
}

function validRevision(value) {
  // A blob URL has one unambiguous ref component. Do not guess a slash-containing branch boundary.
  return typeof value === "string" && /^[A-Za-z0-9_-][A-Za-z0-9._-]{0,199}$/.test(value)
    && value !== "." && value !== ".." && !value.includes("..");
}

function revision(value) {
  if (value === null || value === undefined || value === "") return null;
  if (!validRevision(value)) throw new TypeError("Invalid repository revision");
  return COMMIT.test(value) ? value.toLowerCase() : value;
}

/** Text files only; binary downloads retain their original links. */
export function isRepositoryTextPath(path) {
  if (!validPath(path)) return false;
  if (/\.(?:h\.(?:in|generic)|lm2\.in)$/i.test(path)) return true;
  const name = path.split("/").at(-1);
  return TEXT_EXTENSIONS.has(/\.([a-z0-9+]+)$/i.exec(name)?.[1].toLowerCase())
    || TEXT_BASENAMES.has(name.toLowerCase())
    || /^(?:README|LICENSE|LICENCE|COPYING|COPYRIGHT|NOTICE|NOTICES|AUTHORS|CHANGELOG|Makefile|PATENTS|DISCLAIMER|WARNING)(?:[-.][A-Za-z0-9_.-]+)?$/i.test(name);
}

function sourceHash(hash = "") {
  const match = /^#L([1-9]\d*)(?:-L?([1-9]\d*))?$/i.exec(hash);
  if (!match) return {hash};
  const line = Number(match[1]), lineEnd = Number(match[2] || match[1]);
  if (!Number.isSafeInteger(line) || !Number.isSafeInteger(lineEnd) || lineEnd < line) return {hash};
  return {hash: "#line-" + line, line, lineEnd};
}

/** Parse this repository's GitHub blob/raw URL or a text URL inside this site. */
export function parseRepositorySource(value, {baseUrl, siteUrl, revision: requestedRevision} = {}) {
  let url;
  try { url = new URL(value, baseUrl || siteUrl); } catch { return null; }
  if (!/^https?:$/.test(url.protocol) || url.username || url.password) return null;
  const parts = pathParts(url.pathname);
  if (!parts) return null;
  let path, ref = null, origin;
  if (url.protocol === "https:" && !url.port
      && ["github.com", "raw.githubusercontent.com"].includes(url.hostname)) {
    if (parts[0]?.toLowerCase() !== "michael0xf" || parts[1]?.toLowerCase() !== "lmx") return null;
    const offset = url.hostname === "github.com" ? 3 : 2;
    if (offset === 3 && parts[2] !== "blob") return null;
    if (!validRevision(parts[offset])) return null;
    ref = revision(parts[offset]);
    path = parts.slice(offset + 1).join("/");
    origin = "github";
    if (requestedRevision && revision(requestedRevision) !== ref) return null;
  } else if (siteUrl) {
    const site = directoryUrl(siteUrl);
    if (url.origin !== site.origin || !url.pathname.startsWith(site.pathname)) return null;
    const relative = pathParts(url.pathname.slice(site.pathname.length));
    if (!relative) return null;
    path = relative.join("/");
    try { ref = revision(requestedRevision ?? url.searchParams.get("ref")); } catch { return null; }
    origin = "site";
  } else return null;
  if (!isRepositoryTextPath(path)) return null;
  return {path, revision: ref, origin, ...sourceHash(url.hash)};
}

function checkedReference(reference) {
  if (!reference || !isRepositoryTextPath(reference.path)) throw new TypeError("Invalid repository source path");
  return {...reference, revision: revision(reference.revision), ...sourceHash(reference.hash || "")};
}

/** Keep repository paths independent of the Pages project prefix and preserve the requested ref. */
export function sourceReaderUrl(reference, {htmlUrl, language = "en"}) {
  const ref = checkedReference(reference);
  const url = new URL("read.html", directoryUrl(htmlUrl));
  url.searchParams.set("doc", ref.path);
  url.searchParams.set("lang", language === "ru" ? "ru" : "en");
  if (ref.revision) url.searchParams.set("ref", ref.revision);
  url.hash = ref.hash;
  return url;
}

/** Link back to the loaded file's known ref; an unproven local file has no GitHub URL. */
export function sourceGitHubUrl(reference, {line} = {}) {
  const ref = checkedReference(reference);
  if (!ref.revision) return null;
  const selected = line ?? ref.line ?? /^#line-([1-9]\d*)$/.exec(ref.hash)?.[1];
  const url = fileUrl(ref.path,
    new URL("https://github.com/" + REPOSITORY + "/blob/" + encodeURIComponent(ref.revision) + "/"));
  if (selected !== undefined) {
    const number = typeof selected === "number" ? selected : /^[1-9]\d*$/.test(selected) ? Number(selected) : NaN;
    if (!Number.isSafeInteger(number) || number < 1) throw new TypeError("Invalid source line number");
    url.hash = "L" + number;
  }
  return url;
}

function fileUrl(path, base) {
  return new URL(path.split("/").map(encodeURIComponent).join("/"), base);
}

function rawUrl(reference) {
  return fileUrl(reference.path,
    new URL("https://raw.githubusercontent.com/" + REPOSITORY + "/" + encodeURIComponent(reference.revision) + "/"));
}

function indexEntry(index, path) {
  if (index?.format !== FORMAT || index.repository !== REPOSITORY || !index.files
      || !Object.hasOwn(index.files, path)) return null;
  const item = index.files[path];
  if (!item || !SHA256.test(item.sha256) || !COMMIT.test(item.revision)) return null;
  return {sha256: item.sha256.toLowerCase(), revision: item.revision.toLowerCase(),
    revisions: new Set([item.revision, ...(Array.isArray(item.revisions) ? item.revisions : [])]
      .filter(value => typeof value === "string" && COMMIT.test(value)).map(value => value.toLowerCase()))};
}

/** The optional source map is data, not a list of arbitrary remote fetch URLs. */
export async function loadSourceIndex({siteUrl, fetch: fetcher = globalThis.fetch, signal} = {}) {
  const url = new URL("html/source-files.json", directoryUrl(siteUrl));
  let cache = indexCaches.get(fetcher);
  if (!cache) { cache = new Map(); indexCaches.set(fetcher, cache); }
  if (!signal && cache.has(url.href)) return cache.get(url.href);
  const pending = (async () => {
    const response = await fetcher(url, {cache: "no-cache", credentials: "omit", redirect: "error", signal});
    if (!response.ok) throw new Error("Source index HTTP " + response.status);
    if (response.url && response.url !== url.href) throw new Error("Source index redirected outside its recorded URL");
    const index = await response.json();
    if (index?.format !== FORMAT || index.repository !== REPOSITORY || !index.files || typeof index.files !== "object") {
      throw new Error("Invalid repository source index");
    }
    return index;
  })();
  if (!signal) {
    cache.set(url.href, pending);
    // A transient deployment gap must not disable a later verified fallback.
    pending.catch(() => { if (cache.get(url.href) === pending) cache.delete(url.href); });
  }
  return pending;
}

async function responseText(response, expectedSha256, sourcePath) {
  if (!response.ok) throw new Error("HTTP " + response.status);
  if (!/\.html?$/i.test(sourcePath)
      && /\b(?:text\/html|application\/xhtml\+xml)\b/i.test(response.headers.get("content-type") || "")) {
    throw new Error("The server returned an HTML page instead of source text");
  }
  const bytes = await response.arrayBuffer();
  if (expectedSha256) {
    if (!globalThis.crypto?.subtle) throw new Error("SHA-256 verification is unavailable in this browser context");
    const digest = await globalThis.crypto.subtle.digest("SHA-256", bytes);
    const actual = [...new Uint8Array(digest)].map(byte => byte.toString(16).padStart(2, "0")).join("");
    if (actual !== expectedSha256) throw new Error("Source SHA-256 does not match the recorded revision");
  }
  return new TextDecoder("utf-8").decode(bytes);
}

function aborted(error, signal) {
  return signal?.aborted || error?.name === "AbortError";
}

export class SourceLoadError extends Error {
  constructor(reference, attempts) {
    const detail = attempts.map(item => item.origin + ": " + item.error).join("; ");
    const ref = reference.revision ? " @ " + reference.revision : "";
    super("Could not load " + reference.path + ref + ". " + detail);
    this.name = "SourceLoadError";
    this.reference = reference;
    this.attempts = attempts;
    this.messageRu = "Не удалось загрузить " + reference.path + ref + ". " + detail;
  }
}

/**
 * Explicit GitHub ref: raw exact ref first; local fallback requires matching ref+SHA.
 * Ordinary site link: local bytes first; raw fallback requires a proven immutable ref.
 * A missing file never silently switches to main or to another repository.
 */
export async function loadRepositorySource(reference, {
  siteUrl, fetch: fetcher = globalThis.fetch, sourceIndex, signal,
} = {}) {
  const ref = checkedReference(reference);
  const site = directoryUrl(siteUrl);
  const local = fileUrl(ref.path, site);
  const attempts = [];
  let index = sourceIndex, indexLoaded = sourceIndex !== undefined;
  async function entry() {
    if (!indexLoaded) {
      indexLoaded = true;
      try { index = await loadSourceIndex({siteUrl: site, fetch: fetcher, signal}); }
      catch (error) {
        if (aborted(error, signal)) throw error;
        attempts.push({origin: "source-index", error: error.message});
      }
    }
    return indexEntry(index, ref.path);
  }
  async function attempt(url, origin, selected, expectedSha256 = null) {
    try {
      const response = await fetcher(url, {cache: "no-cache", credentials: "omit", redirect: "error", signal});
      if (response.url && response.url !== url.href) throw new Error("Source redirected outside the requested URL");
      const text = await responseText(response, expectedSha256, ref.path);
      return {text, url, modified: response.headers.get("last-modified"), reference: selected, origin,
        verified: Boolean(expectedSha256), verification: expectedSha256 ? "sha256" : selected.revision ? "requested-ref-url" : "site-url"};
    } catch (error) {
      if (aborted(error, signal)) throw error;
      attempts.push({origin, url: url.href, error: error.message});
      return null;
    }
  }
  if (ref.revision) {
    const supplied = indexEntry(index, ref.path);
    const expected = supplied?.revisions.has(ref.revision) ? supplied.sha256 : null;
    const remote = await attempt(rawUrl(ref), "github-raw", ref, expected);
    if (remote) return remote;
    const recorded = await entry();
    if (recorded?.revisions.has(ref.revision)) {
      const saved = await attempt(local, "site", ref, recorded.sha256);
      if (saved) return saved;
    } else attempts.push({origin: "site", error: "No recorded hash proves a local copy of the requested revision"});
  } else {
    const recorded = await entry();
    const selected = recorded ? {...ref, revision: recorded.revision} : ref;
    const saved = await attempt(local, "site", selected, recorded?.sha256);
    if (saved) return saved;
    if (recorded) {
      const remote = await attempt(rawUrl(selected), "github-raw", selected, recorded.sha256);
      if (remote) return remote;
    } else attempts.push({origin: "github-raw", error: "No verified repository revision is recorded for this path"});
  }
  throw new SourceLoadError(ref, attempts);
}
