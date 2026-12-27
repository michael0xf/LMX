# Sourced at build time only. Take the input on stdin even for unusual paths.
if command -v sha256sum >/dev/null 2>&1; then
    digest() { result=$(sha256sum < "$1") || return 1; printf '%s\n' "${result%% *}"; }
elif command -v shasum >/dev/null 2>&1; then
    digest() { result=$(shasum -a 256 < "$1") || return 1; printf '%s\n' "${result%% *}"; }
else
    echo 'Install sha256sum or shasum on the build machine.' >&2
    exit 2
fi
