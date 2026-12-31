# Shared navigator translation units. The target selects the SQLite VFS
# and may supply a private, adapted copy of a navigator source.
compile_db_sources() {
    for db_unit in page navigator rows transfer; do
        db_source=$1/$db_unit.c
        if [ -n "${3:-}" ] && [ -f "$3/$db_unit.c" ]; then
            db_source=$3/$db_unit.c
        fi
        "$2" "$db_source"
    done
}
