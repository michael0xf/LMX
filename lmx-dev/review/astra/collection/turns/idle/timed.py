"""Instrument only the generated product, leaving the tool and kernel sources alone."""
import re
from pathlib import Path
text = Path('lmx.c').read_text()
def method(prefix):
    m=re.search(r'^static (?:int|unsigned long) (l_'+prefix+r'_[0-9a-f]+)\([^\n;]*\)\n\{',text,re.M)
    if not m: raise SystemExit('Missing method '+prefix)
    return m.group(1)
def stamp(prefix):
    name=method(prefix)
    start=text.index('static int '+name+'(KernelArena * arena, KernelLmx * thread)\n{')
    end=text.index('\n}',start)+2
    return name,start,end
sweep='Collection_arena_thread_sweep' if 'l_Collection_arena_thread_sweep_' in text else 'Collection_arena_thread_collect'
collect=method('Collection_arena_thread_collect')
finish=method('Turn_item_now_body_status_finish')
now=method('Clock_ulong_now')
func,start,end=stamp(sweep)
helpers="""
#include <time.h>
#include <stdlib.h>
static unsigned long idle_ns(void) {
    struct timespec now;
    if (clock_gettime(CLOCK_MONOTONIC, &now)) abort();
    return (unsigned long)now.tv_sec*1000000000UL + now.tv_nsec;
}
static unsigned long swept_ns;
"""
wrapper=text[start:end].replace(func,'idle_sweep',1) + """
static int """+func+"""(KernelArena *arena, KernelLmx *thread) {
    unsigned long then = idle_ns();
    int answer = idle_sweep(arena,thread);
    swept_ns += idle_ns()-then;
    return answer;
}"""
anchor=min(start, text.index('/*@ definition l_IdleLarge_'))
text=text[:anchor]+helpers+text[anchor:start]+wrapper+text[end:]
assert text.count('    while (at < 11) {')>=1
start=text.index('    while (at < 11) {',text.index('/*@ definition l_IdleLarge_'))
end=text.index('    int live = 0;',start)
assert collect in text[start:end]
body=r"""
    unsigned long start_count = arena->collections;
    if (FINISH(item, NOW(), 0) || arena->collections!=start_count+1) return 2;
    unsigned long warm_ns = swept_ns;
    unsigned long allocated = arena->allocated;
    unsigned long count = arena->collections, turns=0;
    unsigned long target=getenv("IDLE_SWEEPS")?strtoul(getenv("IDLE_SWEEPS"),0,10):5;
    if (!target) return 3;
    swept_ns=0;
    unsigned long began=idle_ns();
    while (arena->collections-count < target) {
        if (FINISH(item,NOW(),0)) return 4;
        ++turns;
        if (!(turns&65535UL) && idle_ns()-began > 120000000000UL) return 5;
    }
    unsigned long elapsed=idle_ns()-began;
    printf("turns %lu sweeps %lu allocated_delta %lu warmup_ns %lu elapsed_ns %lu sweep_ns %lu share %.4f%%\n",
           turns, (unsigned long)(arena->collections-count), (unsigned long)(arena->allocated-allocated),
           warm_ns, elapsed, swept_ns, 100.0*swept_ns/elapsed);
    if (arena->allocated!=allocated || arena->collections-count!=target || !swept_ns || swept_ns>elapsed) return 6;
""".replace('FINISH',finish).replace('NOW',now)
text=text[:start]+body+text[end:]
text=text.replace('    printf("live %d allocated ', '    if (live!=100000) return 7;\n    printf("live %d allocated ',1)
Path('timed.c').write_text(text)
