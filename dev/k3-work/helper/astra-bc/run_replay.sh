#!/bin/sh
# helper astra-bc (24 December 2026): the review's default experiment, B and C, exactly as the protocol gives it:
# `python3 lmx-dev/review/astra/24-Dec-2026/replay.py <tool> > application.json 2> application.err` from the root of
# a private copy of the archived tree dc29fac81 (/tmp/k3-helper-astra-bc/tree). The tool is generation 3 built by
# TinyCC from the same tree (/tmp/k3-helper-astra/gen/b/3/lmx). Started through the room queue by room_wsl.sh.
export PYTHONDONTWRITEBYTECODE=1
cd /tmp/k3-helper-astra-bc/tree || exit 2
echo "python: $(python3 --version 2>&1)"
echo "tree commit: $(cat .k3-work)"
python3 lmx-dev/review/astra/24-Dec-2026/replay.py /tmp/k3-helper-astra/gen/b/3/lmx > application.json 2> application.err
echo "replay exit $?"
ls -la application.json application.err
