#!/bin/sh
# The terminal and SDL share the layout, cell writer and action handlers.
# Only substitute device entry/exit, event delivery and device-specific help.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
here=$(cd "$(dirname "$0")" && pwd)
src=$1
{
    sed -n '1,/^    device:$/p' "$src/console.lm2"
    echo '        return: int'
    cat "$here/device.lm2"
    awk '/^        pixelsX:$/ { keep=1 } /^    (event|poll):$/ { exit }
        keep && $0=="            return: Screen\\rows" {print "            return: Screen\\rows - NcNav\\screen\\extra()"; next}
        keep && $1=="c.nc_frame_finish(row" {print "            NcNav\\screenEnd\\finish(row col)"; next}
        keep'  "$src/console.lm2"
    cat "$here/../touch.lm2" "$here/event.lm2"
} > "$src/console.new"
mv "$src/console.new" "$src/console.lm2"
audio_note='Audio playback requires the window edition'
if [ "${LMX_NO_AUDIO:-0}" = 1 ]; then audio_note=$silent_window_note; fi
sed -e 's/Шрифт и размер символов задаёт эмулятор терминала./Масштаб · Ctrl с колесом, плюсом или минусом. Ctrl+0 возвращает высоту документа./' \
    -e 's/LMX Commander needs a terminal/LMX Commander could not open the SDL window/' \
    -e "s/Audio playback requires the window edition/$audio_note/" \
    "$src/window.lm2" > "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
# A real PTY/ConPTY owns a libvterm screen. Pipe logs remain plain text.
cat "$here/screen.lm2" >> "$src/sessions.lm2"
sed -e 's/NcConsole\\line\\put(y + 1 + row x w 3 NcSessions\\screen\\line(id row))/NcSessions\\display\\paint(id (row - s\\offset) (y + 1 + row) x w)/' -e 's/NcConsole\\line\\put(y + 1 0 w 3 NcSessions\\screen\\line(id y))/NcSessions\\display\\paint(id y (y + 1) 0 w)/' "$src/window.lm2" > "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
cp "$here/navigation.lm2" "$here/nav_chat.lm2" "$here/nav_data.lm2" "$src/"
cp "$here/../../font.lm2" "$src/"
cp "$here/paint.lm2" "$here/math.lm2" "$here/plot.lm2" "$src/"
awk -v studio=1 -f "$here/picture.awk" "$src/extra_studio.lm2" > "$src/studio.new"
mv "$src/studio.new" "$src/extra_studio.lm2"
awk -f "$here/picture.awk" "$src/window.lm2" > "$src/window.new"
cat "$here/picture.lm2" >> "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
awk -f "$here/dock.awk" "$src/window.lm2" > "$src/window.new"
cat "$here/dock.lm2" >> "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
sh "$here/math_prebuild.sh" "$src"
