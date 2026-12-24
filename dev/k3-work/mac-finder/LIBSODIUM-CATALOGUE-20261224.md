# libsodium catalogue (read-only), mac-finder for mac-haiku, 2026-12-24

Root: third_party/lmx_c99_compact/vendor/libsodium

## 1. .c under src/libsodium:      143

src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c
src/libsodium/crypto_aead/aegis128l/aegis128l_aesni.c
src/libsodium/crypto_aead/aegis128l/aegis128l_armcrypto.c
src/libsodium/crypto_aead/aegis128l/aegis128l_soft.c
src/libsodium/crypto_aead/aegis256/aead_aegis256.c
src/libsodium/crypto_aead/aegis256/aegis256_aesni.c
src/libsodium/crypto_aead/aegis256/aegis256_armcrypto.c
src/libsodium/crypto_aead/aegis256/aegis256_soft.c
src/libsodium/crypto_aead/aes256gcm/aead_aes256gcm.c
src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c
src/libsodium/crypto_aead/aes256gcm/armcrypto/aead_aes256gcm_armcrypto.c
src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c
src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c
src/libsodium/crypto_auth/crypto_auth.c
src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c
src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c
src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c
src/libsodium/crypto_box/crypto_box.c
src/libsodium/crypto_box/crypto_box_easy.c
src/libsodium/crypto_box/crypto_box_seal.c
src/libsodium/crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c
src/libsodium/crypto_box/curve25519xchacha20poly1305/box_seal_curve25519xchacha20poly1305.c
src/libsodium/crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c
src/libsodium/crypto_core/ed25519/core_ed25519.c
src/libsodium/crypto_core/ed25519/core_ristretto255.c
src/libsodium/crypto_core/ed25519/ref10/ed25519_ref10.c
src/libsodium/crypto_core/hchacha20/core_hchacha20.c
src/libsodium/crypto_core/hsalsa20/core_hsalsa20.c
src/libsodium/crypto_core/hsalsa20/ref2/core_hsalsa20_ref2.c
src/libsodium/crypto_core/keccak1600/armsha3/keccak1600_armsha3.c
src/libsodium/crypto_core/keccak1600/keccak1600.c
src/libsodium/crypto_core/keccak1600/ref/keccak1600_ref.c
src/libsodium/crypto_core/salsa/ref/core_salsa_ref.c
src/libsodium/crypto_core/softaes/softaes.c
src/libsodium/crypto_generichash/blake2b/generichash_blake2.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-avx2.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-ref.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-sse41.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-ssse3.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-ref.c
src/libsodium/crypto_generichash/blake2b/ref/generichash_blake2b.c
src/libsodium/crypto_generichash/crypto_generichash.c
src/libsodium/crypto_hash/crypto_hash.c
src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c
src/libsodium/crypto_hash/sha256/hash_sha256.c
src/libsodium/crypto_hash/sha3/hash_sha3.c
src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c
src/libsodium/crypto_hash/sha512/hash_sha512.c
src/libsodium/crypto_ipcrypt/crypto_ipcrypt.c
src/libsodium/crypto_ipcrypt/ipcrypt_aesni.c
src/libsodium/crypto_ipcrypt/ipcrypt_armcrypto.c
src/libsodium/crypto_ipcrypt/ipcrypt_soft.c
src/libsodium/crypto_kdf/blake2b/kdf_blake2b.c
src/libsodium/crypto_kdf/crypto_kdf.c
src/libsodium/crypto_kdf/hkdf/kdf_hkdf_sha256.c
src/libsodium/crypto_kdf/hkdf/kdf_hkdf_sha512.c
src/libsodium/crypto_kem/crypto_kem.c
src/libsodium/crypto_kem/mlkem768/kem_mlkem768.c
src/libsodium/crypto_kem/mlkem768/ref/kem_mlkem768_ref.c
src/libsodium/crypto_kem/xwing/kem_xwing.c
src/libsodium/crypto_kx/crypto_kx.c
src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c
src/libsodium/crypto_onetimeauth/poly1305/donna/poly1305_donna.c
src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c
src/libsodium/crypto_onetimeauth/poly1305/sse2/poly1305_sse2.c
src/libsodium/crypto_pwhash/argon2/argon2-core.c
src/libsodium/crypto_pwhash/argon2/argon2-encoding.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-avx2.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-avx512f.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-neon.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-ref.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-ssse3.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-wasm32.c
src/libsodium/crypto_pwhash/argon2/argon2.c
src/libsodium/crypto_pwhash/argon2/blake2b-long.c
src/libsodium/crypto_pwhash/argon2/pwhash_argon2i.c
src/libsodium/crypto_pwhash/argon2/pwhash_argon2id.c
src/libsodium/crypto_pwhash/crypto_pwhash.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/crypto_scrypt-common.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/nosse/pwhash_scryptsalsa208sha256_nosse.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/pbkdf2-sha256.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/pwhash_scryptsalsa208sha256.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/scrypt_platform.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/sse/pwhash_scryptsalsa208sha256_sse.c
src/libsodium/crypto_scalarmult/crypto_scalarmult.c
src/libsodium/crypto_scalarmult/curve25519/ref10/x25519_ref10.c
src/libsodium/crypto_scalarmult/curve25519/sandy2x/curve25519_sandy2x.c
src/libsodium/crypto_scalarmult/curve25519/sandy2x/fe51_invert.c
src/libsodium/crypto_scalarmult/curve25519/sandy2x/fe_frombytes_sandy2x.c
src/libsodium/crypto_scalarmult/curve25519/scalarmult_curve25519.c
src/libsodium/crypto_scalarmult/ed25519/ref10/scalarmult_ed25519_ref10.c
src/libsodium/crypto_scalarmult/ristretto255/ref10/scalarmult_ristretto255_ref10.c
src/libsodium/crypto_secretbox/crypto_secretbox.c
src/libsodium/crypto_secretbox/crypto_secretbox_easy.c
src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c
src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c
src/libsodium/crypto_secretstream/xchacha20poly1305/secretstream_xchacha20poly1305.c
src/libsodium/crypto_shorthash/crypto_shorthash.c
src/libsodium/crypto_shorthash/siphash24/ref/shorthash_siphash24_ref.c
src/libsodium/crypto_shorthash/siphash24/ref/shorthash_siphashx24_ref.c
src/libsodium/crypto_shorthash/siphash24/shorthash_siphash24.c
src/libsodium/crypto_shorthash/siphash24/shorthash_siphashx24.c
src/libsodium/crypto_sign/crypto_sign.c
src/libsodium/crypto_sign/ed25519/ref10/keypair.c
src/libsodium/crypto_sign/ed25519/ref10/obsolete.c
src/libsodium/crypto_sign/ed25519/ref10/open.c
src/libsodium/crypto_sign/ed25519/ref10/sign.c
src/libsodium/crypto_sign/ed25519/sign_ed25519.c
src/libsodium/crypto_stream/chacha20/dolbeau/chacha20_dolbeau-avx2.c
src/libsodium/crypto_stream/chacha20/dolbeau/chacha20_dolbeau-avx512.c
src/libsodium/crypto_stream/chacha20/dolbeau/chacha20_dolbeau-ssse3.c
src/libsodium/crypto_stream/chacha20/ref/chacha20_ref.c
src/libsodium/crypto_stream/chacha20/stream_chacha20.c
src/libsodium/crypto_stream/crypto_stream.c
src/libsodium/crypto_stream/salsa20/ref/salsa20_ref.c
src/libsodium/crypto_stream/salsa20/stream_salsa20.c
src/libsodium/crypto_stream/salsa20/xmm6/salsa20_xmm6.c
src/libsodium/crypto_stream/salsa20/xmm6int/salsa20_xmm6int-avx2.c
src/libsodium/crypto_stream/salsa20/xmm6int/salsa20_xmm6int-avx512.c
src/libsodium/crypto_stream/salsa20/xmm6int/salsa20_xmm6int-sse2.c
src/libsodium/crypto_stream/salsa2012/ref/stream_salsa2012_ref.c
src/libsodium/crypto_stream/salsa2012/stream_salsa2012.c
src/libsodium/crypto_stream/salsa208/ref/stream_salsa208_ref.c
src/libsodium/crypto_stream/salsa208/stream_salsa208.c
src/libsodium/crypto_stream/xchacha20/stream_xchacha20.c
src/libsodium/crypto_stream/xsalsa20/stream_xsalsa20.c
src/libsodium/crypto_verify/verify.c
src/libsodium/crypto_xof/shake128/ref/shake128_ref.c
src/libsodium/crypto_xof/shake128/xof_shake128.c
src/libsodium/crypto_xof/shake256/ref/shake256_ref.c
src/libsodium/crypto_xof/shake256/xof_shake256.c
src/libsodium/crypto_xof/turboshake128/ref/turboshake128_ref.c
src/libsodium/crypto_xof/turboshake128/xof_turboshake128.c
src/libsodium/crypto_xof/turboshake256/ref/turboshake256_ref.c
src/libsodium/crypto_xof/turboshake256/xof_turboshake256.c
src/libsodium/randombytes/internal/randombytes_internal_random.c
src/libsodium/randombytes/randombytes.c
src/libsodium/randombytes/sysrandom/randombytes_sysrandom.c
src/libsodium/sodium/codecs.c
src/libsodium/sodium/core.c
src/libsodium/sodium/runtime.c
src/libsodium/sodium/utils.c
src/libsodium/sodium/version.c

## 1b. paths with ref
src/libsodium/crypto_core/ed25519/ref10/ed25519_ref10.c
src/libsodium/crypto_core/hsalsa20/ref2/core_hsalsa20_ref2.c
src/libsodium/crypto_core/keccak1600/ref/keccak1600_ref.c
src/libsodium/crypto_core/salsa/ref/core_salsa_ref.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-avx2.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-ref.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-sse41.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-ssse3.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-ref.c
src/libsodium/crypto_generichash/blake2b/ref/generichash_blake2b.c
src/libsodium/crypto_kem/mlkem768/ref/kem_mlkem768_ref.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-ref.c
src/libsodium/crypto_scalarmult/curve25519/ref10/x25519_ref10.c
src/libsodium/crypto_scalarmult/ed25519/ref10/scalarmult_ed25519_ref10.c
src/libsodium/crypto_scalarmult/ristretto255/ref10/scalarmult_ristretto255_ref10.c
src/libsodium/crypto_shorthash/siphash24/ref/shorthash_siphash24_ref.c
src/libsodium/crypto_shorthash/siphash24/ref/shorthash_siphashx24_ref.c
src/libsodium/crypto_sign/ed25519/ref10/keypair.c
src/libsodium/crypto_sign/ed25519/ref10/obsolete.c
src/libsodium/crypto_sign/ed25519/ref10/open.c
src/libsodium/crypto_sign/ed25519/ref10/sign.c
src/libsodium/crypto_stream/chacha20/ref/chacha20_ref.c
src/libsodium/crypto_stream/salsa20/ref/salsa20_ref.c
src/libsodium/crypto_stream/salsa2012/ref/stream_salsa2012_ref.c
src/libsodium/crypto_stream/salsa208/ref/stream_salsa208_ref.c
src/libsodium/crypto_xof/shake128/ref/shake128_ref.c
src/libsodium/crypto_xof/shake256/ref/shake256_ref.c
src/libsodium/crypto_xof/turboshake128/ref/turboshake128_ref.c
src/libsodium/crypto_xof/turboshake256/ref/turboshake256_ref.c

## 1c. paths with sse/avx/neon/asm/amd64
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-avx2.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-sse41.c
src/libsodium/crypto_generichash/blake2b/ref/blake2b-compress-ssse3.c
src/libsodium/crypto_onetimeauth/poly1305/sse2/poly1305_sse2.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-avx2.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-avx512f.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-neon.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-ssse3.c
src/libsodium/crypto_pwhash/argon2/argon2-fill-block-wasm32.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/nosse/pwhash_scryptsalsa208sha256_nosse.c
src/libsodium/crypto_pwhash/scryptsalsa208sha256/sse/pwhash_scryptsalsa208sha256_sse.c
src/libsodium/crypto_stream/chacha20/dolbeau/chacha20_dolbeau-avx2.c
src/libsodium/crypto_stream/chacha20/dolbeau/chacha20_dolbeau-avx512.c
src/libsodium/crypto_stream/chacha20/dolbeau/chacha20_dolbeau-ssse3.c
src/libsodium/crypto_stream/salsa20/xmm6int/salsa20_xmm6int-avx2.c
src/libsodium/crypto_stream/salsa20/xmm6int/salsa20_xmm6int-avx512.c
src/libsodium/crypto_stream/salsa20/xmm6int/salsa20_xmm6int-sse2.c

## 2. SOURCES: src/libsodium/Makefile.in lines 1055-1186 (libsodium_la_SOURCES)
### unconditional .c
crypto_aead/aegis128l/aead_aegis128l.c
crypto_aead/aegis128l/aegis128l_soft.c
crypto_aead/aegis256/aead_aegis256.c
crypto_aead/aegis256/aegis256_soft.c
crypto_aead/aes256gcm/aead_aes256gcm.c
crypto_aead/chacha20poly1305/aead_chacha20poly1305.c
crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c
crypto_auth/crypto_auth.c
crypto_auth/hmacsha256/auth_hmacsha256.c
crypto_auth/hmacsha512/auth_hmacsha512.c
crypto_auth/hmacsha512256/auth_hmacsha512256.c
crypto_box/crypto_box.c
crypto_box/crypto_box_easy.c
crypto_box/crypto_box_seal.c
crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c
crypto_core/ed25519/ref10/ed25519_ref10.c
crypto_core/hchacha20/core_hchacha20.c
crypto_core/hsalsa20/core_hsalsa20.c
crypto_core/hsalsa20/ref2/core_hsalsa20_ref2.c
crypto_core/keccak1600/armsha3/keccak1600_armsha3.c
crypto_core/keccak1600/keccak1600.c
crypto_core/keccak1600/ref/keccak1600_ref.c
crypto_core/salsa/ref/core_salsa_ref.c
crypto_core/softaes/softaes.c
crypto_generichash/blake2b/generichash_blake2.c
crypto_generichash/blake2b/ref/blake2b-compress-ref.c
crypto_generichash/blake2b/ref/blake2b-ref.c
crypto_generichash/blake2b/ref/generichash_blake2b.c
crypto_generichash/crypto_generichash.c
crypto_hash/crypto_hash.c
crypto_hash/sha256/cp/hash_sha256_cp.c
crypto_hash/sha256/hash_sha256.c
crypto_hash/sha3/hash_sha3.c
crypto_hash/sha512/cp/hash_sha512_cp.c
crypto_hash/sha512/hash_sha512.c
crypto_ipcrypt/crypto_ipcrypt.c
crypto_ipcrypt/ipcrypt_soft.c
crypto_kdf/blake2b/kdf_blake2b.c
crypto_kdf/crypto_kdf.c
crypto_kdf/hkdf/kdf_hkdf_sha256.c
crypto_kdf/hkdf/kdf_hkdf_sha512.c
crypto_kem/crypto_kem.c
crypto_kem/mlkem768/kem_mlkem768.c
crypto_kem/mlkem768/ref/kem_mlkem768_ref.c
crypto_kem/xwing/kem_xwing.c
crypto_kx/crypto_kx.c
crypto_onetimeauth/crypto_onetimeauth.c
crypto_onetimeauth/poly1305/donna/poly1305_donna.c
crypto_onetimeauth/poly1305/onetimeauth_poly1305.c
crypto_pwhash/argon2/argon2-core.c
crypto_pwhash/argon2/argon2-encoding.c
crypto_pwhash/argon2/argon2-fill-block-ref.c
crypto_pwhash/argon2/argon2-fill-block-wasm32.c
crypto_pwhash/argon2/argon2.c
crypto_pwhash/argon2/blake2b-long.c
crypto_pwhash/argon2/pwhash_argon2i.c
crypto_pwhash/argon2/pwhash_argon2id.c
crypto_pwhash/crypto_pwhash.c
crypto_scalarmult/crypto_scalarmult.c
crypto_scalarmult/curve25519/ref10/x25519_ref10.c
crypto_scalarmult/curve25519/scalarmult_curve25519.c
crypto_secretbox/crypto_secretbox.c
crypto_secretbox/crypto_secretbox_easy.c
crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c
crypto_secretstream/xchacha20poly1305/secretstream_xchacha20poly1305.c
crypto_shorthash/crypto_shorthash.c
crypto_shorthash/siphash24/ref/shorthash_siphash24_ref.c
crypto_shorthash/siphash24/shorthash_siphash24.c
crypto_sign/crypto_sign.c
crypto_sign/ed25519/ref10/keypair.c
crypto_sign/ed25519/ref10/open.c
crypto_sign/ed25519/ref10/sign.c
crypto_sign/ed25519/sign_ed25519.c
crypto_stream/chacha20/ref/chacha20_ref.c
crypto_stream/chacha20/stream_chacha20.c
crypto_stream/crypto_stream.c
crypto_stream/salsa20/stream_salsa20.c
crypto_stream/xsalsa20/stream_xsalsa20.c
crypto_verify/verify.c
crypto_xof/shake128/ref/shake128_ref.c
crypto_xof/shake128/xof_shake128.c
crypto_xof/shake256/ref/shake256_ref.c
crypto_xof/shake256/xof_shake256.c
crypto_xof/turboshake128/ref/turboshake128_ref.c
crypto_xof/turboshake128/xof_turboshake128.c
crypto_xof/turboshake256/ref/turboshake256_ref.c
crypto_xof/turboshake256/xof_turboshake256.c
randombytes/randombytes.c
sodium/codecs.c
sodium/core.c
sodium/runtime.c
sodium/utils.c
sodium/version.c
### conditional groups (am__append_N)
@HAVE_TI_MODE_TRUE@am__append_1 = \
@HAVE_TI_MODE_TRUE@	crypto_core/ed25519/ref10/fe_51/base.h \
@HAVE_TI_MODE_TRUE@	crypto_core/ed25519/ref10/fe_51/base2.h \
@HAVE_TI_MODE_TRUE@	crypto_core/ed25519/ref10/fe_51/constants.h \
@HAVE_TI_MODE_TRUE@	crypto_core/ed25519/ref10/fe_51/fe.h \
@HAVE_TI_MODE_TRUE@	include/sodium/private/ed25519_ref10_fe_51.h
@HAVE_TI_MODE_FALSE@am__append_2 = \
@HAVE_TI_MODE_FALSE@	crypto_core/ed25519/ref10/fe_25_5/base.h \
@HAVE_TI_MODE_FALSE@	crypto_core/ed25519/ref10/fe_25_5/base2.h \
@HAVE_TI_MODE_FALSE@	crypto_core/ed25519/ref10/fe_25_5/constants.h \
@HAVE_TI_MODE_FALSE@	crypto_core/ed25519/ref10/fe_25_5/fe.h \
@HAVE_TI_MODE_FALSE@	include/sodium/private/ed25519_ref10_fe_25_5.h
@HAVE_AMD64_ASM_TRUE@am__append_3 = \
@HAVE_AMD64_ASM_TRUE@	crypto_stream/salsa20/xmm6/salsa20_xmm6-asm.S \
@HAVE_AMD64_ASM_TRUE@	crypto_stream/salsa20/xmm6/salsa20_xmm6.c \
@HAVE_AMD64_ASM_TRUE@	crypto_stream/salsa20/xmm6/salsa20_xmm6.h
@HAVE_AMD64_ASM_FALSE@am__append_4 = \
@HAVE_AMD64_ASM_FALSE@	crypto_stream/salsa20/ref/salsa20_ref.c \
@HAVE_AMD64_ASM_FALSE@	crypto_stream/salsa20/ref/salsa20_ref.h
@HAVE_AVX_ASM_TRUE@am__append_5 = \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/consts_namespace.h \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/curve25519_sandy2x.c \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/curve25519_sandy2x.h \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/fe.h \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/fe51.h \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/fe51_invert.c \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/fe51_namespace.h \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/fe_frombytes_sandy2x.c \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/ladder.h \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/ladder_namespace.h \
@HAVE_AVX_ASM_TRUE@	crypto_scalarmult/curve25519/sandy2x/sandy2x.S
@MINIMAL_FALSE@am__append_6 = \
@MINIMAL_FALSE@	crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c \
@MINIMAL_FALSE@	crypto_box/curve25519xchacha20poly1305/box_seal_curve25519xchacha20poly1305.c \
@MINIMAL_FALSE@	crypto_core/ed25519/core_ed25519.c \
@MINIMAL_FALSE@	crypto_core/ed25519/core_ristretto255.c \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/crypto_scrypt-common.c \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/crypto_scrypt.h \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/scrypt_platform.c \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/pbkdf2-sha256.c \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/pbkdf2-sha256.h \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/pwhash_scryptsalsa208sha256.c \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/nosse/pwhash_scryptsalsa208sha256_nosse.c \
@MINIMAL_FALSE@	crypto_scalarmult/ed25519/ref10/scalarmult_ed25519_ref10.c \
@MINIMAL_FALSE@	crypto_scalarmult/ristretto255/ref10/scalarmult_ristretto255_ref10.c \
@MINIMAL_FALSE@	crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c \
@MINIMAL_FALSE@	crypto_shorthash/siphash24/shorthash_siphashx24.c \
@MINIMAL_FALSE@	crypto_shorthash/siphash24/ref/shorthash_siphashx24_ref.c \
@MINIMAL_FALSE@	crypto_sign/ed25519/ref10/obsolete.c \
@MINIMAL_FALSE@	crypto_stream/salsa2012/ref/stream_salsa2012_ref.c \
@MINIMAL_FALSE@	crypto_stream/salsa2012/stream_salsa2012.c \
@MINIMAL_FALSE@	crypto_stream/salsa208/ref/stream_salsa208_ref.c \
@MINIMAL_FALSE@	crypto_stream/salsa208/stream_salsa208.c \
@MINIMAL_FALSE@	crypto_stream/xchacha20/stream_xchacha20.c
@HAVE_LD_OUTPUT_DEF_TRUE@am__append_7 = -Wl,--output-def,libsodium-$(DLL_VERSION).def
@EMSCRIPTEN_FALSE@am__append_8 = librdrand.la
@EMSCRIPTEN_FALSE@am__append_9 = librdrand.la
@EMSCRIPTEN_FALSE@am__append_10 = \
@EMSCRIPTEN_FALSE@	randombytes/sysrandom/randombytes_sysrandom.c
@MINIMAL_FALSE@am__append_11 = \
@MINIMAL_FALSE@	crypto_pwhash/scryptsalsa208sha256/sse/pwhash_scryptsalsa208sha256_sse.c
@HAVE_AMD64_ASM_FALSE@am__append_12 = \
@HAVE_AMD64_ASM_FALSE@	crypto_stream/salsa20/xmm6int/salsa20_xmm6int-sse2.c \
@HAVE_AMD64_ASM_FALSE@	crypto_stream/salsa20/xmm6int/salsa20_xmm6int-sse2.h \
@HAVE_AMD64_ASM_FALSE@	crypto_stream/salsa20/xmm6int/u0.h \
@HAVE_AMD64_ASM_FALSE@	crypto_stream/salsa20/xmm6int/u1.h \
@HAVE_AMD64_ASM_FALSE@	crypto_stream/salsa20/xmm6int/u4.h
