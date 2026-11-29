"""k3n_probe6.lm2: k3n_probe5.lm2 (a line every 2000 calls with counters) plus the number of arrays (pools) of the arena
at each point -- lmx_arena_find_profiled walks this list at every allocation.

    python make_k3n2_probe6.py
"""
import io

TMP = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
OLD_PREDEF = 'predef: "l2src/lmx_clock.h.lm1"\n'
NEW_PREDEF = 'predef: "l2src/lmx_clock.h.lm1"\npredef: "l2src/lmx_pool.h.lm1"\n'
OLD_LOCALS = "    size_t: ranges 0U\n"
NEW_LOCALS = "    size_t: ranges 0U\n    size_t: pools 0U\n    @: pool c.LmxPool 0\n"
OLD_READ = "                ranges := c.lmx_arena_index_len(arena)\n"
NEW_READ = (
    "                ranges := c.lmx_arena_index_len(arena)\n"
    "                pools := 0U\n"
    "                pool := (cast: (c.LmxPool@) arena\\arrays)\n"
    "                while: pool != 0\n"
    "                    pools := pools + 1U\n"
    "                    pool := (cast: (c.LmxPool@) pool\\next)\n"
    "                ---\n")
OLD_PRINTF = 'words %zu, types %zu, impl %zu, ranges %zu\\n", i, (cast: (ullong) (c.lmx_clock_now() - started)), g\\names_len, st\\count, arena\\type_rows_count, arena\\impl_len, ranges)'
NEW_PRINTF = 'words %zu, types %zu, impl %zu, ranges %zu, pools %zu\\n", i, (cast: (ullong) (c.lmx_clock_now() - started)), g\\names_len, st\\count, arena\\type_rows_count, arena\\impl_len, ranges, pools)'


def main():
    text = io.open(TMP + "k3n_probe5.lm2", encoding="utf-8", newline="").read()
    for old, new in ((OLD_PREDEF, NEW_PREDEF), (OLD_LOCALS, NEW_LOCALS), (OLD_READ, NEW_READ), (OLD_PRINTF, NEW_PRINTF)):
        assert text.count(old) == 1, old[:60]
        text = text.replace(old, new)
    io.open(TMP + "k3n_probe6.lm2", "w", encoding="utf-8", newline="").write(text)
    print("k3n_probe6.lm2 written")


if __name__ == "__main__":
    main()
