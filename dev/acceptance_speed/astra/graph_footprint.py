"""Measure the arena that the bootstrap's real generated source-graph constructor fills."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess


PROBE = r'''
static void measure_chunks(const LmContext *context) {
    size_t chunks = 0, used = 0, reserved = 0;
    for (const LmChunk *chunk = context->message.first; chunk; chunk = chunk->next) {
        ++chunks;
        used += chunk->used;
        reserved += chunk->capacity + offsetof(LmChunk, bytes);
    }
    printf("{\"chunks\":%zu,\"usedBytes\":%zu,\"requestedChunkBytes\":%zu}",
           chunks, used, reserved);
}

int main(void) {
    LmContext context;
    lm_context_init(&context);
    printf("{\"pointerBytes\":%zu,\"structureBytes\":%zu,\"contextBeforeGraph\":",
           sizeof(void *), sizeof(Lmx));
    measure_chunks(&context);
    lm_build_graph(&context);
    printf(",\"contextAfterGraph\":");
    measure_chunks(&context);
    printf(",\"scopeTableSlots\":%zu,\"graphInstructionBytes\":%zu,"
           "\"slotNameRows\":%zu,\"comments\":%zu,\"internedStrings\":%zu}\n",
           sizeof lm_graph_scopes / sizeof *lm_graph_scopes,
           sizeof(uint32_t) * (lm_graph_scope_code_count + lm_graph_code_count),
           context.names->length, context.comments->length, *context.string_count);
    lm_context_destroy(&context);
    return 0;
}
'''


def measure(case: Path, output: Path, cc: str) -> dict:
    binary = (case / "translated.c").read_bytes()
    sha = hashlib.sha256(binary).hexdigest()
    manifest = json.loads((case / "closure.json").read_bytes())
    if manifest["output_sha256"] != sha:
        raise ValueError("The generated C differs from its closure manifest")
    source = binary.decode("utf-8")
    signature = "\nstatic void lm_build_graph(LmContext *e) {\n"
    if source.count(signature) != 1:
        raise ValueError("Expected one bootstrap source-graph constructor")
    # Generated top-level functions close at column zero. This prefix contains
    # the original prelude, declarations, tables and entire graph constructor.
    end = source.index("\n}\n", source.index(signature) + len(signature)) + 3
    output.mkdir(parents=True, exist_ok=True)
    probe = output / "graph-probe.c"
    executable = output / ("graph-probe.exe" if os.name == "nt" else "graph-probe")
    probe.write_text(source[:end] + PROBE, encoding="utf-8", newline="\n")
    subprocess.run([cc, "-std=c99", "-O0", "-Werror=implicit-function-declaration",
                    str(probe), "-o", str(executable)], check=True)
    done = subprocess.run([str(executable.resolve())], capture_output=True, check=True, timeout=120)
    result = {"entry": manifest["entry"], "target": manifest["target_os"], "model": manifest["data_model"],
              "inputSources": len(manifest["sources"]), "cSha256": sha, **json.loads(done.stdout)}
    (output / "graph-footprint.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path, help="case directory containing translated.c and closure.json")
    parser.add_argument("output", type=Path, help="directory for generated probe and measurements")
    parser.add_argument("--cc", default=os.environ.get("CC", "gcc"))
    args = parser.parse_args()
    print(json.dumps(measure(args.case, args.output, args.cc), indent=2))
