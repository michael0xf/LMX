// The runner (../run/runner.lm2) made ready once and started many times: the memory of the module, with the kernel's graph read, is kept without its empty pages, and every program begins
// with a copy of it in a module of its own.
import { System, Exit } from './wasi.mjs';
const WORDS = ['/lmx', '/p/recipe.lm2', '/p', '/p/program.lm2', 'ready'], PAGE = 4096;
export const RECIPE = 'recipe:\n    product: "lmx.c"\n    checks:\n';

export class Ready {
    // module: the compiled module of the runner; text: the bytes of its lmx.lmx; env: the environment of every program
    static async made(module, text, env = []) {
        const one = new Ready();
        let said = '';
        const system = new System({ args: WORDS, files: { '/lmx.lmx': text }, env, out: bytes => { said += new TextDecoder().decode(bytes); } });
        const instance = await WebAssembly.instantiate(module, system.imports);
        const code = system.start(instance), told = /^ready (\d+)/m.exec(said);
        if (code !== 0 || !told) throw new Error(`the runner is not ready: exit ${code}: ${said}`);
        one.module = module;
        one.method = Number(told[1]);
        one.stack = instance.exports.__stack_pointer.value;
        one.size = instance.exports.memory.buffer.byteLength;
        // the runs of pages that hold anything: [where, bytes]
        const words = new Uint32Array(instance.exports.memory.buffer), held = at => { for (let i = at / 4, end = i + PAGE / 4; i < end; i++) if (words[i] !== 0) return true; return false; };
        one.runs = [];
        for (let at = 0; at < one.size;) {
            if (!held(at)) { at += PAGE; continue; }
            const from = at;
            while (at < one.size && held(at)) at += PAGE;
            one.runs.push([from, new Uint8Array(instance.exports.memory.buffer).slice(from, at)]);
        }
        return one;
    }
    get bytes() { return this.runs.reduce((n, r) => n + r[1].length, 0); }
    // files: the files of the program under /p; out(bytes, descriptor); input: the bytes of the standard input; missing(path): see System. The exit of the program; a stop of the module
    // itself is thrown on
    run(files, out, input, missing) {
        const system = this.system = new System({ args: WORDS, files: { '/p/recipe.lm2': RECIPE, ...files }, out, input });
        system.missing = missing;
        const { memory, __stack_pointer, __indirect_function_table } = new WebAssembly.Instance(this.module, system.imports).exports;
        memory.grow((this.size - memory.buffer.byteLength) / 65536);
        const all = new Uint8Array(memory.buffer);
        for (const [at, bytes] of this.runs) all.set(bytes, at);
        __stack_pointer.value = this.stack;
        system.memory = memory;
        this.refused = false; // whether the runner itself ended the run, exits 64 to 67: it adds 256 to them here (runner.lm2)
        try { const exit = __indirect_function_table.get(this.method)(); this.refused = exit >= 256; return exit & 255; } catch (e) { if (e instanceof Exit) return e.code & 255; throw e; }
    }
}
