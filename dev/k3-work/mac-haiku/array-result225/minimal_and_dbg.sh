#!/bin/sh
set -u
sh dev/k3-work/mac-haiku/array-result225/dbg_build.sh
python3 -B dev/k3-work/mac-haiku/array-result225/minimal_join.py
