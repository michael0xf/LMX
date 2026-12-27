#!/bin/sh
# Refuse to ship a glibc requirement above the Ubuntu 22.04 baseline.
# Check the version needs of every ELF file, including the launcher.
set -eu
export LC_ALL=C
for file do
    rows=$(readelf --wide --version-info "$file")
    printf '%s\n' "$rows" | awk -v file="$file" '
        /Name: GLIBC_/ {
            found=1
            name=$3
            split(substr(name,7),v,".")
            if (name !~ /^GLIBC_2[.][0-9]+([.][0-9]+)?$/ || v[2]+0>35) {
                print file " requires " name ". Build against glibc 2.35 or earlier."
                bad=1
            }
        }
        END {
            if (!found) print file ": no glibc version information"
            exit (bad || !found)
        }' >&2
done
