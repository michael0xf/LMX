# shims.sh (mac-haiku, pkt 71): what the Linux scripts need on this Mac, sourced by bash. The repository files stay as they are.
realpath() { python3 -c 'import os,sys; print(os.path.abspath(sys.argv[-1]))' "$@"; }
sha256sum() { shasum -a 256 "$@"; }
export -f realpath sha256sum
