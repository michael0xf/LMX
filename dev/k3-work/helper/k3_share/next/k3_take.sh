# tools/k3_take.sh : the take step of the shares. Sourced by tools/k3_share.sh and tools/k3_share_paths.sh; not run by itself.
# The share sets T before it calls k3_take: the prefix of its temporary files (its own trap removes them).
# The reset in k3_take also drops whatever is staged in the shared index; nobody stages (the shares go by exact paths), so it stays.
#
# k3_take OLD NEW : the checkout's HEAD moves from OLD (its HEAD before the share) to NEW (the commit on main), and it takes what
# main changed between them, but only where the disk still holds OLD's version byte for byte (or has no file, where OLD had none).
# A file that already holds NEW's version is left alone. Any other file that differs from main stays as it is and is named, one
# line per file. Every file is judged before anything is written.

# git with the settings of the shares; a name with a non-ASCII letter is printed as it is (not as octal escapes in quotes)
g() { git -c gc.auto=0 -c maintenance.auto=false -c core.safecrlf=false -c core.quotePath=false "$@"; }
# the same with the temporary index of the share (env, not a prefix of g: sh keeps a variable set before a function)
i() { env GIT_INDEX_FILE="$T" git -c gc.auto=0 -c core.safecrlf=false "$@"; }
# a file here, by "norm" (its blob id as git stores it) or "raw" (its bytes as they are): the id, "absent", or "other" (a folder, a link)
k3_here() {
  if [ -L "$1" ]; then echo other
  elif [ -f "$1" ]; then if [ "$2" = raw ]; then g hash-object --no-filters "$1"; else g hash-object --path="$1" "$1"; fi
  elif [ -e "$1" ]; then echo other
  else echo absent; fi
}
k3_take() {
  k3_old=$1; k3_new=$2
  g diff --no-renames --name-only "$k3_old" "$k3_new" > "$T.changed"; : > "$T.take"
  while IFS= read -r k3_f; do
    case $k3_f in '"'*) echo "left as it is, git quotes its name (control character): $k3_f"; continue ;; esac
    k3_o=$(g rev-parse -q --verify "$k3_old:$k3_f" 2>/dev/null) || k3_o=absent
    k3_c=$(g rev-parse -q --verify "$k3_new:$k3_f" 2>/dev/null) || k3_c=absent
    if [ "$(k3_here "$k3_f" norm)" = "$k3_c" ]; then :
    elif [ "$(k3_here "$k3_f" raw)" = "$k3_o" ]; then printf '%s\n' "$k3_f" >> "$T.take"
    else echo "left as it is, changed or missing here: $k3_f"; fi
  done < "$T.changed"
  g reset -q --mixed "$k3_new" || return 1
  while IFS= read -r k3_f; do
    if g cat-file -e "$k3_new:$k3_f" 2>/dev/null; then printf '%s\n' "$k3_f"; else rm -f -- "$k3_f"; fi
  done < "$T.take" > "$T.out"
  [ -s "$T.out" ] && { g checkout-index -q -f -u --stdin < "$T.out" || echo "could not write some files of main, see above"; }
  return 0
}
