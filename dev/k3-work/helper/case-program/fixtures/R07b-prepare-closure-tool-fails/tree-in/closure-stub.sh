#!/bin/sh
# fixture stand-in for the closure tool: it refuses the --case-closure call with its own words
echo "closure stub: refused $*" >&2
exit 3
