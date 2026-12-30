# Sourced before Commander's positional arguments. A command-line
# switch also applies to the subordinate builders, including cross builds.
while [ "$#" -gt 0 ]; do
    case $1 in
        nographics|--no-graphics) export LMX_NO_GRAPHICS=1 ;;
        noaudio|--no-audio) export LMX_NO_AUDIO=1 ;;
        --) shift; break ;;
        *) break ;;
    esac
    shift
done
case ${LMX_NO_GRAPHICS:-0}:${LMX_NO_AUDIO:-0} in
    [01]:[01]) ;;
    *) echo 'LMX_NO_GRAPHICS and LMX_NO_AUDIO must be 0 or 1.' >&2; exit 2 ;;
esac
if [ "${LMX_NO_GRAPHICS:-0}" = 1 ]; then
    unset NC_SDL NC_SDL_CHECK NC_MIRROR_RUNTIME SDL_RUNTIME SDL3_NATIVE
fi
if [ "${LMX_NO_AUDIO:-0}" = 1 ]; then unset LMX_TEST_AUDIO; fi

require_graphics() {
    if [ "${LMX_NO_GRAPHICS:-0}" = 1 ]; then
        echo "$0 requires graphics. Remove nographics/--no-graphics or unset LMX_NO_GRAPHICS." >&2
        exit 2
    fi
}

# The same note is stored in the window graph, even after stripping the executable.
silent_window_note='Audio playback is disabled in this build'
window_without_audio() {
    if [ -f "$1/lmx.lmx" ]; then
        LC_ALL=C grep -aFq "$silent_window_note" "$1/lmx.lmx"
    else
        [ -f "$1/lmx_commander.lmx" ] && LC_ALL=C grep -aFq "$silent_window_note" "$1/lmx_commander.lmx"
    fi
}
