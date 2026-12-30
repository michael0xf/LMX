#!/bin/sh
# Preserve Commander's public editor and playlist interfaces. Use one native
# output device for both, with the same checked PCM decoder as the editor.
set -eu
src=$1
native=$2
here=$(cd "$(dirname "$0")" && pwd)
grep -q '^    backend:$' "$src/tools_ui.lm2"
{
    sed '/^    # The terminal has no playback session/,$d' "$src/tools_ui.lm2"
    cat "$here/player.lm2"
    sed -n '/^    player:$/,$p' "$native/audio/enabled.lm2" |
        sed -e 's/c\.ma_sound_at_end/c.nc_sb_at_end/g' \
            -e 's/c\.ma_sound_start/c.nc_sb_start/g' \
            -e 's/c\.ma_sound_stop/c.nc_sb_pause/g' \
            -e 's/c\.MA_SUCCESS/0/g' \
            -e 's/c\.ma_sound_seek_to_second(active .*/c.nc_sb_seek(active position)/'
} > "$src/tools_ui.new"
test "$(grep -c '^    backend:$' "$src/tools_ui.new")" = 1
mv "$src/tools_ui.new" "$src/tools_ui.lm2"
sed '/^    play:$/,$s/c\.nc_au_/c.nc_sb_/g' "$src/audio_file.lm2" > "$src/audio_file.new"
mv "$src/audio_file.new" "$src/audio_file.lm2"
sed 's/Audio playback requires the window edition/Set BLASTER for Sound Blaster playback/' "$src/window.lm2" > "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
