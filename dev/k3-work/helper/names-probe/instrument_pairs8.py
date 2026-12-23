#!/usr/bin/env python3
"""instrument_pairs8.py (helper, 23 December 2026): instrument_chains8.py for the address table of TWO WORDS a slot (the key at
slots[2*at], the row at slots[2*at+1]; the change of names.lm2 on this branch). The counting search reads the key beside the row,
and the row only as the answer, with the same counters as instrument.py (examined, outcome) and the same eight-frame chain.
The lookup and the output of the tool do not change.

usage: instrument_pairs8.py TOOL_C OUT_DIR (as instrument.py)."""
import sys

import instrument as I

PAIRS_FIND = r'''static KernelLmx * l_Names_name_index_address_find_10570ed9e81fd241(KernelNameIndex * index, void * address)
{
    size_t at = l_Names_address_to_size_t_hash_2f6dfc3c084a5144(address) & (index->mask);
    size_t tries = 0U;
    unsigned long long examined = 0ULL;
    int outcome = 0;
    KernelLmx * result = 0;
    probe_note_call(index, address, (void **) __builtin_frame_address(0));
    while (tries <= (index->mask)) {
    KernelLmx * held = (((KernelLmx *)(index->slots[2U * at + 1U])));
    examined = examined + 1ULL;
    if (held == 0) {
    outcome = 2;
    break;
    }
    if (index->slots[2U * at] == address) {
    outcome = 1;
    result = held;
    break;
    }
    at = ((at + 1U) & (index->mask));
    tries = (tries + 1U);
    }
    if (outcome == 0) {
    outcome = 3;
    }
    probe_note_result(outcome, examined);
    return result;
}
'''

I.NEW_FIND = PAIRS_FIND

# the eight-frame chain of instrument_chains8 (it changes I.PROBE_BLOCK when imported; it runs its own main only as a script)
import instrument_chains8  # noqa: E402,F401

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: instrument_pairs8.py TOOL_C OUT_DIR")
    I.main()
