"""k3n_probe5.lm2: the four bodies of k3n_probe4.lm2 (the tail first) with a line every 2000 calls: the ticks since the
previous point and the counters that can grow with the calls -- rows of names, interned words of the graph state,
type rows and implements entries of the arena, registered ranges.

    python make_k3n2_probe5.py
"""
import io

TMP = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
OLD = (
    "        while: i < 10000\n"
    "            status := c.lmx_graph_call_data(g, 0, code, 1)\n"
    "            i := i + 1\n"
    "        ---\n")
NEW = (
    "        while: i < 10000\n"
    "            status := c.lmx_graph_call_data(g, 0, code, 1)\n"
    "            i := i + 1\n"
    "            if: i % 2000 = 0\n"
    "                st := c.lmx_graph_state()\n"
    "                ranges := c.lmx_arena_index_len(arena)\n"
    "                c.printf(\"    %d: %llu ticks, names %zu, words %zu, types %zu, impl %zu, ranges %zu\\n\", i, (cast: (ullong) (c.lmx_clock_now() - started)), g\\names_len, st\\count, arena\\type_rows_count, arena\\impl_len, ranges)\n"
    "                started := (cast: (ullong) c.lmx_clock_now())\n"
    "            ---\n"
    "        ---\n")
OLD_LOCALS = (
    "    size_t: names 0\n"
    "    while: half < 2\n")
NEW_LOCALS = (
    "    size_t: names 0\n"
    "    @: st c.LmxGraphState 0\n"
    "    size_t: ranges 0U\n"
    "    while: half < 2\n")


def main():
    text = io.open(TMP + "k3n_probe4.lm2", encoding="utf-8", newline="").read()
    assert text.count(OLD) == 1 and text.count(OLD_LOCALS) == 1
    text = text.replace(OLD, NEW).replace(OLD_LOCALS, NEW_LOCALS)
    io.open(TMP + "k3n_probe5.lm2", "w", encoding="utf-8", newline="").write(text)
    print("k3n_probe5.lm2 written")


if __name__ == "__main__":
    main()
