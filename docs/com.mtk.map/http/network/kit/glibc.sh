#!/bin/sh
# Show the actual GNU libc versions needed to run each ELF file.
set -eu
export LC_ALL=C
for file do
    rows=$(readelf --wide --version-info "$file")
    printf '%s\n' "$rows" | awk -v file="$file" '
        /Name: GLIBC_/ && !seen[$3]++ { print file, $3 }
        END { if (!length(seen)) print file ": no glibc version information" }'
done
