#!/bin/sh
# lm3-each.sh PROGRAM... (haiku, 27 Dec 2026): lm3-run.sh once per program, each in its own shell, so that a crash of one program does not end the next one. No build (the product is cached).
for p in "$@"; do
  sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/models-m2-m4/lm3-run.sh "$p"
done
echo "lm3-each done"
