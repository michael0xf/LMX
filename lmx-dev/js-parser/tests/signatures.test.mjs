import test from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

function check(text, source = "probe.lmx") {
  return JSON.parse(execFileSync(process.execPath,
    [fileURLToPath(new URL("../check.mjs", import.meta.url))], {
      input: JSON.stringify({ sources: [{ source, text }] }),
      encoding: "utf8",
    }));
}

test("named signatures pass the documentation syntax frontend", () => {
  const text = [
    "Application:",
    "    AngleInput:",
    "        int: k",
    "        return: int",
    "    Angle :: @AngleInput",
    "    RealFunction :: (double: radians; return: double)",
    "    KeyRule :: @KeyInput",
    "    RealFunction :: double -> double",
    "",
  ].join("\n");
  const response = check(text);
  assert.equal(response.results.length, 1);
  assert.equal(response.results[0].status, "parsed");
  assert.deepEqual(response.results[0].errors, []);
  assert.deepEqual(response.results[0].unsupported, []);
});