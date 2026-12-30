#!/bin/sh
# The same panel modules own the captions, hit tests and commands in both
# front ends. The terminal keeps its normal full-height interactive shell.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
src=$1
cp "$here/gui/navigation.lm2" "$here/gui/nav_data.lm2" "$here/gui/nav_chat.lm2" "$src/"
awk '
    $1=="c.nc_frame_finish(row" {
        print "            NcNav\\screenEnd\\finish(row col)"
        count++
        next
    }
    {print}
    END {if (count!=1) exit 2}
' "$src/console.lm2" > "$src/console.new"
mv "$src/console.new" "$src/console.lm2"
