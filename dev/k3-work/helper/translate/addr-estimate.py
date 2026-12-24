#!/usr/bin/env python3
"""addr-estimate.py (helper, 24 December 2026): what the address table costs in a translation, and what it would cost if a record's
name were asked once per node. Reads the profile of translate-profile.sh (analyze.py's table: share of the own time) and the counts of
its counting run (`count name`). The address functions are those of the names module that look up, bind, hash or widen the table of
addresses; the lookups are the calls of the lookups (`Names_arena_address_lookup`, `Names_name_index_address_find`); the nodes are the
bindings of a record's name (`Names_arena_address_record_bind`), a proxy for the nodes asked once each. Estimate: the share of the own
time that the lookups take, times the part of the lookups that would go away (1 - nodes / lookups). An estimate: a lookup costs the same
whichever record it asks for.
usage: addr-estimate.py PROFILE COUNTS [NODE_FUNCTION]
"""
import re
import sys

ADDRESS = re.compile(r"^Names_(arena_address|name_index|arena_slot_lookup|arena_name_index|address_to_size_t_hash|"
                     r"text_count_to_size_t_hash|arena_to_ref_name_index|arena_row|arena_address_record)")
# the asks: one call of Names_arena_address_lookup is one ask of a record's name by its address; the lookup's own cost is its rows and the
# probes of its find (the find is called from the row's find, which the lookup calls, so the probes are not asks of their own)
ASKS = "Names_arena_address_lookup"
LOOKUP_COST = ("Names_arena_address_lookup", "Names_arena_address_row_find", "Names_name_index_address_find")


def short(name):
    name = re.sub(r"^l_", "", name)
    return re.sub(r"_[0-9a-f]{16}$", "", name)


def profile_rows(path):
    rows = []
    for line in open(path, encoding="utf-8", errors="replace"):
        if line.startswith("callers of"):
            break
        m = re.match(r"^\s*(\d+)\s+([\d.]+)%\s+(\d+)\s+(\S.*)$", line)
        if m:
            rows.append((float(m.group(2)), int(m.group(3)), short(m.group(4).strip())))
    return rows


def counts(path):
    out = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        parts = line.split()
        if len(parts) == 2 and parts[0].isdigit():
            name = short(parts[1])
            out[name] = out.get(name, 0) + int(parts[0])
    return out


def main():
    profile, count_path = sys.argv[1], sys.argv[2]
    node_name = sys.argv[3] if len(sys.argv) > 3 else "Names_arena_address_record_bind"
    rows = profile_rows(profile)
    calls = counts(count_path)
    total_calls = sum(calls.values())
    addr_rows = [r for r in rows if ADDRESS.match(r[2])]
    addr_share = sum(r[0] for r in addr_rows)
    print("own-time rows read: %d (the table's top rows; the address functions among them)" % len(rows))
    for share, samples, name in addr_rows:
        print("  %6.2f%%  %8d  %s  (calls %d)" % (share, samples, name, calls.get(name, 0)))
    print("address functions, own time: %.2f%%" % addr_share)
    lookup_share = sum(r[0] for r in rows if r[2] in LOOKUP_COST)
    asks = calls.get(ASKS, 0)
    nodes = calls.get(node_name, 0)
    print("total calls of the translation: %d" % total_calls)
    print("asks of a name by address (%s): %d" % (ASKS, asks))
    print("the lookups' own time (%s): %.2f%%" % (", ".join(LOOKUP_COST), lookup_share))
    print("nodes (bindings of a record's name, %s): %d" % (node_name, nodes))
    if asks and 0 < nodes <= asks:
        saved = lookup_share * (1.0 - float(nodes) / asks)
        print("asks per node now: %.1f" % (float(asks) / nodes))
        print("if each node asked once: about %.2f%% of the own time saved (the binding and the rest of the table stay)" % saved)
    else:
        print("no estimate: the nodes are not fewer than the asks")


if __name__ == "__main__":
    main()
