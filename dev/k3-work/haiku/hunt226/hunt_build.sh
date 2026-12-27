#!/bin/sh
# hunt_build.sh (haiku, 27 Dec 2026): the three translator tools of the hunt, built by gcc -O1 with the switches of lmx.build (default row) into
# /tmp/k3-haiku-hunt/<name>/lmx (WSL scratch):
#   plain  the 226 seed C (bb8f8a1a0bedf6a6) as it is;
#   zero   the same C with every address-hash multiplier made 0 (2654435761U and the second term 40503U), so every hash of an address is 0;
#   coll   Opus's colliding C (/tmp/k3-opus-coll/b/lmx.c), as it is (its node numbers differ from the seed: see the page).
# The multiplier counts are printed before the build: the zero variant must change exactly the eight hash lines and nothing else.
set -u
H=/tmp/k3-haiku-hunt
SEED=$H/seed226.c
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
mkdir -p "$H/plain" "$H/zero" "$H/coll" || exit 2
git -C /mnt/c/Nyasha_Planet/LMX show ae6ce71a4:seed/linux/lmx.c > "$SEED" || { echo "SEED MISSING"; exit 3; }
echo "seed sha16 $(sha256sum "$SEED" | cut -c1-16) (expect bb8f8a1a0bedf6a6)"
echo "multiplier 2654435761U: seed $(grep -c 2654435761U "$SEED"), 40503U: seed $(grep -c 40503U "$SEED")"
sed -e 's/2654435761U/0U/g' -e 's/\* 40503U/* 0U/g' "$SEED" > "$H/zero/lmx.c" || exit 4
echo "zero changed lines: $(diff "$SEED" "$H/zero/lmx.c" | grep -c '^>')"
cp "$SEED" "$H/plain/lmx.c" || exit 4
cp /tmp/k3-opus-coll/b/lmx.c "$H/coll/lmx.c" || exit 4
for v in plain zero coll; do
  ( cd "$H/$v" && gcc -O1 $FL -o lmx lmx.c -latomic -lm ) || { echo "BUILD $v FAILED"; exit 5; }
  echo "$v built: sha16 $(sha256sum "$H/$v/lmx" | cut -c1-16) size $(wc -c < "$H/$v/lmx")"
done
echo "build done $(date '+%H:%M:%S')"
