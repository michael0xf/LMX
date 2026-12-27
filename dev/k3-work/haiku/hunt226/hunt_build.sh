#!/bin/sh
# hunt_build.sh (haiku, 27 Dec 2026): the four translator tools of the hunt, built by gcc -O1 with the switches of lmx.build (default row) into
# /tmp/k3-haiku-hunt/<name>/lmx (WSL scratch). Two pairs, each compared with its own plain (the same C, the same compiler):
#   seed pair (226 seed, bb8f8a1a0bedf6a6, layout of src/ by component):
#     plain  the seed C as it is;
#     zero   the same C with every address-hash multiplier made 0 (2654435761U and the second term 40503U): every hash of an address is 0;
#   release pair (C of the release, 8ab0279c55e10c36, flat kernel-3 layout):
#     t226f  the release C as it is (/tmp/k3-opus-t226f/lmx.c);
#     coll   the release C with Opus's five changed lines (/tmp/k3-opus-coll/b/lmx.c): the only difference from t226f is the hash (checked below).
# Tools already built are not built again. The multiplier counts are printed before the build: the zero variant must change exactly the eight hash lines.
set -u
H=/tmp/k3-haiku-hunt
SEED=$H/seed226.c
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
mkdir -p "$H/plain" "$H/zero" "$H/t226f" "$H/coll" || exit 2
git -C /mnt/c/Nyasha_Planet/LMX show ae6ce71a4:seed/linux/lmx.c > "$SEED" || { echo "SEED MISSING"; exit 3; }
echo "seed sha16 $(sha256sum "$SEED" | cut -c1-16) (expect bb8f8a1a0bedf6a6)"
echo "multiplier 2654435761U: seed $(grep -c 2654435761U "$SEED"), 40503U: seed $(grep -c 40503U "$SEED")"
sed -e 's/2654435761U/0U/g' -e 's/\* 40503U/* 0U/g' "$SEED" > "$H/zero/lmx.c" || exit 4
echo "zero changed lines: $(diff "$SEED" "$H/zero/lmx.c" | grep -c '^>')"
cp "$SEED" "$H/plain/lmx.c" || exit 4
cp /tmp/k3-opus-t226f/lmx.c "$H/t226f/lmx.c" || exit 4
cp /tmp/k3-opus-coll/b/lmx.c "$H/coll/lmx.c" || exit 4
# each tool reads its own program text beside it (lmx.lmx): the seed's text for the seed pair, the release's text for the release pair
git -C /mnt/c/Nyasha_Planet/LMX show ae6ce71a4:seed/linux/lmx.lmx > "$H/plain/lmx.lmx" || { echo "SEED TEXT MISSING"; exit 4; }
cp "$H/plain/lmx.lmx" "$H/zero/lmx.lmx" || exit 4
cp /tmp/k3-opus-t226f/lmx.lmx "$H/t226f/lmx.lmx" || exit 4
cp /tmp/k3-opus-coll/b/lmx.lmx "$H/coll/lmx.lmx" || exit 4
echo "texts: seed sha16 $(sha256sum "$H/plain/lmx.lmx" | cut -c1-16), release sha16 $(sha256sum "$H/t226f/lmx.lmx" | cut -c1-16) (expect 6cbba9db4a1df9a8 for the release)"
echo "t226f sha16 $(sha256sum "$H/t226f/lmx.c" | cut -c1-16) (expect 8ab0279c55e10c36)"
echo "release pair: changed lines t226f -> coll: $(diff "$H/t226f/lmx.c" "$H/coll/lmx.c" | grep -c '^<') (expect 5)"
echo "seed pair: changed lines plain -> zero: $(diff "$H/plain/lmx.c" "$H/zero/lmx.c" | grep -c '^<') (expect 8)"
for v in plain zero t226f coll; do
  if [ -x "$H/$v/lmx" ]; then
    echo "$v already built: sha16 $(sha256sum "$H/$v/lmx" | cut -c1-16)"
    continue
  fi
  ( cd "$H/$v" && gcc -O1 $FL -o lmx lmx.c -latomic -lm ) || { echo "BUILD $v FAILED"; exit 5; }
  echo "$v built: sha16 $(sha256sum "$H/$v/lmx" | cut -c1-16) size $(wc -c < "$H/$v/lmx")"
done
echo "build done $(date '+%H:%M:%S')"
