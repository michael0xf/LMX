# Preserve the conventional separator for paths starting with a dash.
if [ "${1:-}" = -- ]; then shift; fi

# The same note is stored in the window graph, even after stripping the executable.
silent_window_note='Audio playback is disabled in this build'
window_without_audio() {
    if [ -f "$1/lmx.lmx" ]; then
        LC_ALL=C grep -aFq "$silent_window_note" "$1/lmx.lmx"
    else
        [ -f "$1/lmx_commander.lmx" ] && LC_ALL=C grep -aFq "$silent_window_note" "$1/lmx_commander.lmx"
    fi
}
