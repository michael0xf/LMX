#!/bin/sh
# Adapt the generated entry, keeping the Tool's startup, setjmp/turn loop
# and shutdown. Only a local message can retain a root between two turns.
# Fail closed if the generated ABI changes. The CLI never uses this step.
set -eu
export LC_ALL=C
# Only the application SDK embeds an MCP catalogue through SQLite.
awk -v compact="${LMX_COMPACT_SDK:-0}" '
/^#include <lmx_sqlite3.c>$/ {
    print
    print "#include \"lmx_mcp_catalogue.h\""
    database++
    next
}
# The host owns argv. Capture the Windows environment once in li_init.
/^    argv = l_Platform_arguments_vector_[a-z0-9]+\(argc, argv\);$/ { args++; next }
/^    if \(l_Platform_env_fill_fill_[a-z0-9]+\(\) != 0\) [{]$/ {
    print "    if (!li_tls_ready) {"
    env++
    next
}
# The graph reader already uses embedded bytes. Do not require /proc or
# derive a sidecar filename from the host executable.
/^\/[*]@ definition / { load_graph = ($3 ~ /^l_Stub_load_graph_/) }
load_graph && /^    if .*l_Platform_buffer_size_binary_[a-z0-9]+\(path, 4096U\)/ {
    sub(/l_Platform_buffer_size_binary_[a-z0-9]+\(path, 4096U\)/, "strcpy(path, \"lmx-embedded\")")
    path++
}
# A missed shutdown deadline must retain the graph. On retry only settle
# the remaining children, without issuing a second end notification.
/^\/[*]@ definition l_Stub_finish_run_/ { shutdown=1 }
shutdown && /^    KernelArena [*] arena = / {
    print
    print "    if (!li_port || !li_port->settling) {"
    guard++
    next
}
# Only guard the end notification. 233 leaves the root on three paths:
# missing arena, failed settle and successful shutdown. A retry needs
# the root to remain current for Settle, just like a first attempt.
shutdown && /^    if \(arena == 0\) [{]$/ {
    print "    }"
    notified++
}
shutdown && /^    l_Thread_item_to_int_leave_/ {
    leave++
    if (leave == 2) {
        print "    if (li_port) { li_port->settling = 1; return -1; }"
        retry++
    }
}
shutdown && /the program ends with a Thread of its own still at work/ {
    if (leave != 2) exit 2
    missed++
}
shutdown && /^    l_Ownership_arena_release_/ {
    if (leave != 3 || missed != 1) exit 2
    settled++
    shutdown=0
}
/^    if \(l_Platform_tls_key_make_[a-z0-9]+\(\) != 0\) [{]$/ {
    print "    if (!li_tls_ready) {"
    key++
    next
}
/^\/[*]@ main main[*]\// { entry=1 }
entry && /^    KernelArena [*] arena = l_Stub_open_run_/ {
    print "    KernelLmx *thread = li_port ? li_port->root : NULL;"
    print "    if (!thread) {"
    start++
}
entry && /^    KernelLmx [*] thread = l_Stub_begin_run_/ {
    sub("KernelLmx \\* thread =", "thread =")
    begin++
}
entry && /^    jmp_buf point;$/ { print "    }"; print "    KernelLmx *lm0_graph = ak_current_graph(thread);"; landing++ }
entry && /^    return l_Stub_finish_run_/ {
    print "    if (li_port && !li_port->closing) {"
    print "        ak_landing(thread, NULL);"
    print "        li_port->root = thread;"
    print "        return answer;"
    print "    }"
    finish++
}
{ print }
END { if (start!=1 || begin!=1 || landing!=1 || finish!=1 || (database+0)!=(compact ? 0 : 1) || key!=1 ||
          env!=1 || path!=1 || args!=1 || guard!=1 || notified!=1 || leave!=3 || retry!=1 || settled!=1) exit 2 }
' "$1" > "$1.tmp" || { echo "Unsupported SDK entry in generated kernel." >&2; exit 2; }
mv "$1.tmp" "$1"
