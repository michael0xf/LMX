#!/usr/bin/env python3
# COPIED-METHOD-ROW-20261227, section 7: «the address of the kernel's graph is in every arena» — a Thread made by Thread\arena_graph_limit\create in an arena
# the program opened itself had none (only the stub and Thread\…\of hand it, thread.lm2 :41), so a unit of sys.translate fell back to that Thread's graph.
# The arena of every Thread made here takes it from the Thread that makes it, where it has none. usage: python3 -I apply_thread_program_graph.py TREE
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/thread.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                item := Message\\arena_graph_view\\thread(arena graph view)
                if: item = 0
                    return: 0
                fields :@ThreadFields item_to_ref_ThreadFields\\fields(item)
                if: fields = 0
                    return: 0
                @KernelLmx:
                    mail := Post\\arena\\create(arena)
                    slot := Schedule\\arena_owner_limit\\create(arena item limit)
'''
new = '''                item := Message\\arena_graph_view\\thread(arena graph view)
                if: item = 0
                    return: 0
                fields :@ThreadFields item_to_ref_ThreadFields\\fields(item)
                if: fields = 0
                    return: 0
                # the kernel is one for the process: the arena of every made Thread holds its address, as thread.lm2's other maker hands it
                maker :@KernelLmx Thread\\ref_lmx\\current()
                if: maker != 0 && arena\\program_graph = 0
                    making :@KernelArena item_to_ref_KernelArena\\arena(maker)
                    if: making != 0
                        arena\\program_graph := making\\program_graph
                @KernelLmx:
                    mail := Post\\arena\\create(arena)
                    slot := Schedule\\arena_owner_limit\\create(arena item limit)
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied thread program graph")
