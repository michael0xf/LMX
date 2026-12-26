#!/bin/sh
# the files of the circle, from a copy of the repository ($1) and the books of the shared checkout: kernel, tests, libraries, the application documents, the book programs
cd "$1" || exit 2
{ find lmx-dev/kernel-3 lmx-dev/libraries -name '*.lm2'; find docs/com.mtk.map -name '*.lmx' -o -name '*.lm2'; find dev/k3-work/astra-web/books -name '*.lm2' 2>/dev/null; } | sort
