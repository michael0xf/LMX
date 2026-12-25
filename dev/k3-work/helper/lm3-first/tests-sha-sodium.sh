#!/bin/sh
# tests-sha-sodium.sh (helper, 25 December 2026): builds and runs the two tests of the crypto package on kernel 217 of the export 20261225-190030,
# one after the other, through build-test.sh: sha256_vectors.lm2 (the new group D of crypto.sources: the empty text, "abc" and the 56-byte text) and
# sodium_vectors.lm2 (the 13 checks of the package before group D, a regression test for the same packages). Each product's exit code is its result.
S=${S:-20261225-190030}
REPO=/mnt/c/Nyasha_Planet/LMX
MINE=$REPO/dev/k3-work/helper/lm3-first
sh "$MINE/build-test.sh" "$S" case-sha256 "$REPO/lmx-dev/libraries/crypto/tests/sha256_vectors.lm2" 'SHA256Vectors\run'
echo "=================== next test"
sh "$MINE/build-test.sh" "$S" case-sodium "$REPO/lmx-dev/libraries/crypto/tests/sodium_vectors.lm2" 'SodiumVectors\run'
echo "tests-sha-sodium done"
