#!/bin/sh
# Keep Commander, all application modules, the LMX interpreter and packages
# together. Replace just the operating-system parts before calling Tool.
set -eu
dos=$(cd "$(dirname "$0")" && pwd)
native=$(cd "$dos/../../../../../../docs/com.mtk.map/lmx_commander/native" && pwd)
m=$(cd "$1" && pwd)
sh "$dos/screen/assemble.sh" "$m"
{
    sed 's/nc_pipe_/nc_dos_pipe_/g' "$native/win/endpoint.lm2"
    sed -n '/^NcApi:$/,$p' "$m/api.lm2"
} > "$m/api.new"
mv "$m/api.new" "$m/api.lm2"
{
    sed -n '/^include: "<stdio.h>"$/,/^    ---$/p' "$m/sessions.lm2"
    sed -e '/^    #/d' -e 's/nc_win_/nc_dos_/g' -e '/^                line :/,+3d' -e 's/@line\[0\] tty/cmd tty/' "$native/win/child.lm2"
    sed -n '/^    slots:$/,$p' "$m/sessions.lm2"
} > "$m/sessions.new"
mv "$m/sessions.new" "$m/sessions.lm2"
{
    echo 'include: "<cJSON.h>"'
    sed -n '/^NcShared:$/,/^    ---$/p' "$m/shared.lm2"
    sed 's/nc_win_/nc_dos_/g' "$native/win/shared_child.lm2"
    sed -n '/^    view:$/,$p' "$m/shared.lm2"
} > "$m/shared.new"
mv "$m/shared.new" "$m/shared.lm2"
for unit in archive operations text tools_ui; do
    # FAT file stamps have second precision. Preserve the equality checks.
    sed -E 's/:c\.timespec ([a-z]+)\\st_([mc])tim$/:c.timespec c.nc_dos_stamp(\1\\st_\2time)/' "$m/$unit.lm2" > "$m/$unit.new"
    mv "$m/$unit.new" "$m/$unit.lm2"
done
sh "$dos/session/assemble.sh" "$m"
sed -i 's/\.lmx-part-%d-%lld" c.getpid()/C%07llx.tmp"/' "$m/operations.lm2"
sed -i 's/\.lmx-rename.pending/RENAME.LOG/g' "$m/rename_io.lm2"
sed -i 's@fd :int directory\\open(c.AT_FDCWD "/" mode)@fd :int c.nc_dos_root(path)\n            path += c.nc_dos_prefix(path)@' "$m/operations.lm2"
grep -q nc_dos_root "$m/operations.lm2"
# An app shortcut contains a launcher, never use its LMX field as QR data.
sed -i '/^    session:$/,/^        release:$/s/if: p\\focus >= 0 \&\& NcDirectory/if: p\\focus >= 0 \&\& NcFileList.links\\here(p) = 0 \&\& NcDirectory/' "$m/qr_ui.lm2"
sed -i 's/c\.write(f\\output buf size)/c.nc_dos_write_part(f\\output buf size f\\entry)/g' "$m/operations.lm2"
test "$(grep -c nc_dos_write_part "$m/operations.lm2")" = 2
# Avoid treating launcher contents as a selected document.
sed -i '/^    target:$/,/^    source:$/s/if: p\\mode != 0 || p\\focus/if: NcFileList.links\\here(p) || p\\mode != 0 || p\\focus/' "$m/extra_markdown.lm2"
sed -i '/^            if: action = 5$/,/^            if: action = 0$/s/if: index < 0 || NcDirectory/if: NcFileList.links\\here(p) || index < 0 || NcDirectory/' "$m/window.lm2"
# The foreground command interpreter gets its own full-screen DOS session.
sed -i 's/"Терминал · cmd.exe"/"Терминал · COMMAND.COM"/g; s/"cmd.exe \/d"/"COMMAND.COM"/g' "$m/window.lm2"
