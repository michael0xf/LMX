import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

const reader = readFileSync(new URL("../../html/reader.js", import.meta.url), "utf8");
const begin = reader.indexOf("  // THE PUBLISHED COPY.");
const end = reader.indexOf("  let sourceLinks, sourceLinksRequest;", begin);
assert.ok(begin >= 0 && end > begin);

// The reader of a copy of the site at site, where the addresses in served are answered with their status and text.
function copyAt(site, served) {
  const asked = [], notes = [];
  const section = { before: note => notes.push(note) };
  const document = { createElement: () => ({ parts: [], append(...parts) { this.parts.push(...parts); } }) };
  const fetch = async address => {
    const href = String(address);
    asked.push(href);
    const [status, text] = served[href] || [404, "missing"];
    return new Response(text, {status, headers: {"last-modified": "Thu, 24 Dec 2026 00:00:00 GMT"}});
  };
  const api = runInNewContext(reader.slice(begin, end) + "\n({siteFetch,tellPublished});",
    { URL, Response, Map, fetch, document, section, site: new URL(site), t: en => en });
  return { ...api, asked, notes };
}

const mirror = "https://mirror.test/LMX/";
const published = "https://michael0xf.github.io/LMX/";

for (const status of [403, 404]) {
  test(`a file the site answers ${status} for is taken from the published site, and the page says so`, async () => {
    const at = copyAt(mirror, {[mirror + "docs/spec/README.md"]: [status, "no"], [published + "docs/spec/README.md"]: [200, "# Specification"]});
    const response = await at.siteFetch(new URL("docs/spec/README.md", mirror), {cache: "no-cache"});
    assert.equal(response.ok, true);
    assert.equal(await response.text(), "# Specification");
    assert.equal(response.headers.get("last-modified"), "Thu, 24 Dec 2026 00:00:00 GMT");
    at.tellPublished(mirror + "docs/spec/README.md#part");
    assert.equal(at.notes.length, 1);
    assert.equal(at.notes[0].parts[1].href, published + "docs/spec/README.md");
  });
}

test("a file missing on the published site too gives the answer of this site", async () => {
  const at = copyAt(mirror, {[mirror + "README.md"]: [403, "no"]});
  const response = await at.siteFetch(mirror + "README.md");
  assert.equal(response.status, 403);
  at.tellPublished(mirror + "README.md");
  assert.equal(at.notes.length, 0);
});

test("a served file, an address outside the site and the published site itself are asked once", async () => {
  const served = copyAt(mirror, {[mirror + "OWNER.md"]: [200, "owner"]});
  assert.equal((await served.siteFetch(mirror + "OWNER.md")).ok, true);
  await served.siteFetch("https://other.test/x.md");
  assert.deepEqual(served.asked, [mirror + "OWNER.md", "https://other.test/x.md"]);
  const own = copyAt(published, {});
  assert.equal((await own.siteFetch(published + "gone.md")).status, 404);
  assert.deepEqual(own.asked, [published + "gone.md"]);
});
