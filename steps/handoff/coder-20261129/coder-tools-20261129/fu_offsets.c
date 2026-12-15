/* Working tool of coder: the offsets of the fields of the P0 records the gdb scripts of the slice P0/MIX A2 read in a
   production tool that has no debug information (the numbers come from the C header the candidate's build wrote, never
   from a hand).   gcc -I HEADERS/l1src -I HEADERS/l2src -o a2_offsets.exe a2_offsets.c && a2_offsets.exe > offsets.txt */
#include <stddef.h>
#include <stdio.h>
#include "p0.lm1.h"

#define O(t, f) printf(#t "." #f " %d\n", (int) offsetof(t, f))

int main(void)
{
    printf("sizeof.LmP0StreamState %d\n", (int) sizeof(LmP0StreamState));
    printf("sizeof.LmP0LayoutScan %d\n", (int) sizeof(LmP0LayoutScan));
    printf("sizeof.LmP0FenceScan %d\n", (int) sizeof(LmP0FenceScan));
    O(LmP0Document, source_length);
    O(LmP0Document, source_capacity);
    O(LmP0Document, source_incomplete);
    O(LmP0Document, stream);
    O(LmP0Document, diagnostic);
    O(LmP0StreamState, offset);
    O(LmP0StreamState, line);
    O(LmP0StreamState, phase);
    O(LmP0StreamState, need_offset);
    O(LmP0StreamState, layout);
    O(LmP0StreamState, fence);
    O(LmP0StreamState, disabled);
    O(LmP0LayoutScan, scan_index);
    O(LmP0LayoutScan, depth);
    O(LmP0LayoutScan, region);
    O(LmP0LayoutScan, mark_depth);
    O(LmP0LayoutScan, mark_open);
    O(LmP0LayoutScan, token);
    O(LmP0LayoutScan, token_prefixed);
    O(LmP0LayoutScan, token_stage);
    O(LmP0LayoutScan, token_quote);
    O(LmP0LayoutScan, fence_char);
    O(LmP0LayoutScan, token_start);
    O(LmP0LayoutScan, token_line);
    O(LmP0LayoutScan, fence_count);
    O(LmP0LayoutScan, prefix_done);
    O(LmP0LayoutScan, prefix_from);
    O(LmP0LayoutScan, prefix_offset);
    O(LmP0LayoutScan, prefix_indent);
    O(LmP0LayoutScan, prefix_dots);
    O(LmP0LayoutScan, prefix_stage);
    O(LmP0FenceScan, kind);
    O(LmP0FenceScan, stage);
    O(LmP0FenceScan, line_start);
    O(LmP0FenceScan, line);
    O(LmP0FenceScan, fence_count);
    O(LmP0FenceScan, scan_start);
    O(LmP0FenceScan, scan_index);
    O(LmP0FenceScan, scan_line);
    O(LmP0FenceScan, content_start);
    O(LmP0FenceScan, content_end);
    O(LmP0DisabledScan, subphase);
    O(LmP0DisabledScan, offset);
    O(LmP0DisabledScan, line);
    O(LmP0Diagnostic, code);
    return 0;
}
