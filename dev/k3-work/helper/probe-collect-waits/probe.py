#!/usr/bin/env python3
# helper, 24 December 2026: a probe variant of collect_waits (join188's tests/collect_waits.lm2) that prints two values: `said` (the Door's
# answer in queue) and whether the arena holds a wait after the queue (arena\waits). Anchors are checked to match exactly once.
import sys

SRC = "/tmp/k3-tree-opus-j188/lmx-dev/kernel-3/tests/collect_waits.lm2"
DST = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/probe/collect_waits_probe.lm2"

with open(SRC, encoding="utf-8") as f:
    text = f.read()

anchor_queue = "            arena\\door := 0\n"
anchor_run = "        wait :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)\n"
for a in (anchor_queue, anchor_run):
    if text.count(a) != 1:
        sys.exit("anchor not found once: " + repr(a))

probe_block = (
    '            Platform\\text_code\\line("said_nonzero", (cast: (int) (said != 0)))\n'
    '            refusal_probe :@P0Document 0\n'
    '            read_probe :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text Memory\\text\\measure(text) @refusal_probe)\n'
    '            Platform\\text_code\\line("read_graph_nonzero", (cast: (int) (read_probe != 0)))\n'
    '            Platform\\text_code\\line("read_refusal_nonzero", (cast: (int) (refusal_probe != 0)))\n'
    '            probe_block :@@ Door\\arena_graph_to_ref_ref\\block(arena read_probe)\n'
    '            Platform\\text_code\\line("block_nonzero", (cast: (int) (probe_block != 0)))\n'
    '            if: probe_block != 0\n'
    '                Platform\\text_code\\line("ended_nonzero", (cast: (int) (Door\\arena_graph_to_ref_ref\\ended(arena read_probe probe_block) != 0)))\n'
    '                probe_group :@KernelLmx (cast: (@KernelLmx) probe_block@)\n'
    '                probe_method :@@ 0\n'
    '                if: length(probe_group) != 0U\n'
    '                    probe_method := (cast: (@@) probe_group\\storage) + (length(probe_group) - 1U)\n'
    '                Platform\\text_code\\line("method_nonzero", (cast: (int) (probe_method != 0)))\n'
    '                if: probe_method != 0\n'
    '                    Platform\\text_code\\line("method_frame", (cast: (int) (Printer\\arena_place\\field(arena probe_method) = Printer\\field\\frame)))\n'
)
text = text.replace(anchor_queue, probe_block + anchor_queue)
text = text.replace(
    anchor_run,
    anchor_run + '        Platform\\text_code\\line("waits_nonzero", (cast: (int) (arena\\waits != 0)))\n',
)
with open(DST, "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
print("probe written:", DST)
