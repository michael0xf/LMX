// Rebuild Tool from the shipped source tree, then run the rebuilt Tool.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {compile} from './compile.mjs';
import {launch, selfBuild} from './lmx.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const [source = path.join(here, '../core/src'), output = 'rebuilt'] = process.argv.slice(2);
const replay = path.join(output, 'replay');
const sample = path.join(output, 'sample');
const product = path.join(sample, 'product');
assert.equal(await selfBuild(source, output), 0);
compile(output);
assert.equal(await selfBuild(source, replay, output), 0);
for (const file of ['lmx.c', 'lmx.lmx', 'lmx.build']) {
    const original = fs.readFileSync(path.join(output, file));
    assert(original.equals(fs.readFileSync(path.join(replay, file))), 'Rebuilt Tool changed ' + file);
}
fs.mkdirSync(sample);
const recipe = path.join(sample, 'recipe.lm2');
const program = path.join(sample, 'program.lm2');
fs.writeFileSync(recipe, 'recipe:\n    start: compact\n    product: "lmx.c"\n    checks:\n');
fs.writeFileSync(program, '40 + 2\n');
assert.equal(await launch({tool: output, translate: [recipe, sample, program, product]}), 0);
assert.equal(fs.readFileSync(path.join(product, 'lmx.lmx'), 'utf8').trim(), '42');
compile(product);
assert.equal(await launch({tool: product}), 42);
console.log('PASS: rebuilt WASI Tool reproduced C, graph and settings, then built and ran 40 + 2, exit 42.');
