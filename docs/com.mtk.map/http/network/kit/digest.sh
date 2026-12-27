# Build-time file digests for the launcher and release manifest.
if command -v sha256sum >/dev/null 2>&1; then
    digest() { result=$(sha256sum < "$1") || return 1; printf '%s\n' "${result%% *}"; }
elif command -v cmake >/dev/null 2>&1; then
    digest() { result=$(cmake -E sha256sum "$1") || return 1; printf '%s\n' "${result%% *}"; }
else
    echo 'Install sha256sum or CMake on the build machine.' >&2
    exit 2
fi
