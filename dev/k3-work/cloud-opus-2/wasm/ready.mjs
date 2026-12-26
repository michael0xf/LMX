// The runner (../run/runner.lm2) made ready once and started many times: the memory of the module, with the kernel's graph read, is kept, and every program begins with a copy of it.
import { System, Exit } from './wasi.mjs';
const WORDS = ['/lmx', '/p/recipe.lm2', '/p', '/p/program.lm2', 'ready'];
export const RECIPE = 'recipe:\n    product: "lmx.c"\n    checks:\n';

export class Ready {
    // module: the compiled module of the runner; text: the bytes of its lmx.lmx; env: the environment of every program
    static async made(module, text, env = []) {
        const one = new Ready();
        let said = '';
        one.module = module;
        one.system = new System({ args: WORDS, files: { '/lmx.lmx': text }, env, out: bytes => { said += new TextDecoder().decode(bytes); } });
        one.instance = await WebAssembly.instantiate(module, one.system.imports);
        const code = one.system.start(one.instance), told = /^ready (\d+),/m.exec(said);
        if (code !== 0 || !told) throw new Error(`the runner is not ready: exit ${code}: ${said}`);
        one.method = Number(told[1]);
        one.stack = one.instance.exports.__stack_pointer.value;
        one.memory = new Uint8Array(one.instance.exports.memory.buffer).slice();
        return one;
    }
    // files: the files of the program under /p; out(bytes, descriptor); input: the bytes of the standard input; missing(path): see System. The exit of the program; a stop of the module
    // itself is thrown on
    run(files, out, input, missing) {
        this.system.begin({ args: WORDS, files: { '/p/recipe.lm2': RECIPE, ...files }, out, input });
        this.system.missing = missing;
        // a memory that grew cannot be made smaller: the program after it gets a module of its own
        if (this.instance.exports.memory.buffer.byteLength !== this.memory.length) {
            this.instance = new WebAssembly.Instance(this.module, this.system.imports);
            this.system.memory = this.instance.exports.memory;
            this.system.memory.grow((this.memory.length - this.system.memory.buffer.byteLength) / 65536);
        }
        const { __stack_pointer, __indirect_function_table } = this.instance.exports;
        new Uint8Array(this.system.memory.buffer).set(this.memory);
        __stack_pointer.value = this.stack;
        try { return __indirect_function_table.get(this.method)() & 255; } catch (e) { if (e instanceof Exit) return e.code & 255; throw e; }
    }
}
