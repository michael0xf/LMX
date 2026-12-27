#!/bin/sh
# Resolve the Tool's salted, internal identifiers, without exporting them.
# Fail the SDK build on a missing or ambiguous kernel operation.
set -eu
export LC_ALL=C
awk '
NR == FNR { alias[$2]=$1; next }
/^\/\*@ prototype l_/ {
    symbol=$3
    sub(/\*\/$/, "", symbol)
    name=symbol
    sub(/^l_/, "", name)
    sub(/_[0-9a-f]+$/, "", name)
    if (name in alias) {
        found[name]++
        print "#define ak_" alias[name] " " symbol
    }
}
END {
    for (name in alias) if (found[name]!=1) {
        print "Expected one kernel method: " name > "/dev/stderr"
        failed=1
    }
    exit failed
}' - "$1" >"$2" <<'METHODS'
host install_hostRequest_serve
create Arena_chunk_size_create
start Types_arena_to_int_start
destroy Arena_arena_release
read L1Graph_arena_bytes_count_refusal_read
refusal Document_document_close
write Writer_arena_structure_to_int_refusal
group Graph_arena_parent_count_create
slots L1Graph_slots_count
slot L1Graph_slot_at_address
cell Graph_cell_asked_fill
record Records_arena_description_parent_count_c
type Records_value_type_of
name Names_arena_slot_bytes_count_bind
utf8 Literal_text_end_index_utf8
integer Types_arena_record_to_int_integer
exact Numbers_arena_record_to_int_exact
numeric Types_arena_record_to_ref_lmx_numeric
family Types_item_to_ref_lmx_numeric
env Platform_env_fill_fill
finish Stub_finish_run
tls Platform_tls_key_make
get Platform_tls_slot_to_ref_read
free_tls Platform_tls_release_run
landing Stub_landing_set
current_graph Thread_item_to_ref_lmx_graph
set Platform_tls_ref_to_int_write
METHODS
