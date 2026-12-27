# Source kits for the existing Commander recipes in lmx-dev/libraries.
set(https_libs "${collection}/../../lmx-dev/libraries")
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS
    "${https_libs}/crypto/crypto.sources" "${https_libs}/install/install.sources")
set(tls_root "${collection}/vendor/mbedtls")
file(GLOB tls_c RELATIVE "${tls_root}" CONFIGURE_DEPENDS "${tls_root}/library/*.c")
file(GLOB tls_h RELATIVE "${tls_root}" "${tls_root}/library/*.h"
    "${tls_root}/include/mbedtls/*.h" "${tls_root}/include/psa/*.h")
# No CPU-specific assembly or alternative memory allocator in either port.
list(REMOVE_ITEM tls_h library/aesce.h library/aesni.h library/padlock.h
    library/bignum_mod_raw.h library/bignum_mod_raw_invasive.h library/check_crypto_config.h
    include/mbedtls/compat-2.x.h include/mbedtls/config_adjust_legacy_from_psa.h
    include/mbedtls/memory_buffer_alloc.h)
package(mbedtls base:mbedtls Apache-2.0 KIT ENTRY include/mbedtls/ssl.h
    SOURCES ${tls_c} HEADERS ${tls_h}
    NOTICE "Commander TLS profile. Use the configuration in lmx-dev/libraries/install/https.")

# crypto.sources alone lacks the three units needed by the signed installer.
set(sodium_c "")
foreach(pkg crypto install)
    file(STRINGS "${https_libs}/${pkg}/${pkg}.sources" rows REGEX "^[ \t]*libsodium/")
    foreach(row IN LISTS rows)
        string(STRIP "${row}" row)
        string(REGEX REPLACE "^libsodium/" "" path "${row}")
        list(APPEND sodium_c "${path}")
    endforeach()
endforeach()
list(REMOVE_DUPLICATES sodium_c)
set(sodium_root "${collection}/vendor/libsodium")
# The product includes <sodium.h>, which imports the public headers. Select
# only the private headers for crypto.defines, including the ARM64 NEON row.
file(GLOB sodium_h RELATIVE "${sodium_root}"
    "${sodium_root}/src/libsodium/include/sodium.h"
    "${sodium_root}/src/libsodium/include/sodium/*.h")
list(REMOVE_ITEM sodium_h src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h)
set(sodium_private
    include/sodium/private/chacha20_ietf_ext.h include/sodium/private/common.h
    include/sodium/private/ed25519_ref10.h include/sodium/private/ed25519_ref10_fe_25_5.h
    include/sodium/private/implementations.h include/sodium/private/mutex.h
    include/sodium/private/softaes.h
    crypto_aead/aegis128l/aegis128l_common.h crypto_aead/aegis128l/aegis128l_soft.h
    crypto_aead/aegis128l/implementations.h
    crypto_aead/aegis256/aegis256_common.h crypto_aead/aegis256/aegis256_soft.h
    crypto_aead/aegis256/implementations.h
    crypto_core/ed25519/ref10/fe_25_5/base.h crypto_core/ed25519/ref10/fe_25_5/base2.h
    crypto_core/ed25519/ref10/fe_25_5/constants.h crypto_core/ed25519/ref10/fe_25_5/fe.h
    crypto_core/ed25519/ref10/safegcd.h crypto_generichash/blake2b/ref/blake2.h
    crypto_ipcrypt/implementations.h crypto_ipcrypt/ipcrypt_soft.h
    crypto_onetimeauth/poly1305/donna/poly1305_donna.h
    crypto_onetimeauth/poly1305/donna/poly1305_donna32.h
    crypto_onetimeauth/poly1305/onetimeauth_poly1305.h
    crypto_pwhash/argon2/argon2-core.h crypto_pwhash/argon2/argon2-encoding.h
    crypto_pwhash/argon2/argon2.h crypto_pwhash/argon2/blake2b-long.h
    crypto_pwhash/argon2/blamka-round-ref.h crypto_pwhash/argon2/blamka-round-neon.h
    crypto_scalarmult/curve25519/ref10/x25519_ref10.h
    crypto_scalarmult/curve25519/scalarmult_curve25519.h
    crypto_sign/ed25519/ref10/sign_ed25519_ref10.h
    crypto_stream/chacha20/ref/chacha20_ref.h crypto_stream/chacha20/stream_chacha20.h
    crypto_stream/salsa20/ref/salsa20_ref.h crypto_stream/salsa20/stream_salsa20.h)
list(TRANSFORM sodium_private PREPEND "src/libsodium/")
package(libsodium base:libsodium "ISC + BSD + CC0 + embedded notices" KIT ENTRY src/libsodium/include/sodium.h
    SOURCES ${sodium_c} HEADERS ${sodium_h} ${sodium_private}
    NOTICE "Commander subset. See lmx-dev/libraries/{crypto,install} for sources, configuration and version.h.")

# Read the same source groups as install/https/{build,win}.sh.
set(curl_root "${collection}/vendor/curl")
file(READ "${curl_root}/lib/Makefile.inc" curl_lists)
string(REPLACE "\\\n" " " curl_lists "${curl_lists}")
foreach(ext c h)
    string(TOUPPER "${ext}" kind)
    string(REGEX MATCHALL "LIB_[A-Z_]*${kind}FILES[ \t]+=[^\n]*" groups "${curl_lists}")
    string(REGEX MATCHALL "[-A-Za-z0-9_/]+[.]${ext}" curl_${ext} "${groups}")
    list(TRANSFORM curl_${ext} PREPEND "lib/")
endforeach()
# Both ports set HAVE_CONFIG_H and USE_MBEDTLS. Omit headers of disabled
# protocols, authentication schemes, other TLS engines and non-target hosts.
list(REMOVE_ITEM curl_h
    lib/arpa_telnet.h lib/curl_ed25519.h lib/curl_fnmatch.h lib/curl_fopen.h
    lib/curl_get_line.h lib/curl_gssapi.h lib/curl_md4.h lib/curl_md5.h
    lib/curl_ntlm_core.h lib/curl_sasl.h lib/curl_sha512_256.h lib/fileinfo.h
    lib/ftp-int.h lib/setup-os400.h lib/setup-vms.h lib/vauth/digest.h
    lib/vquic/cf-ngtcp2-cmn.h lib/vquic/cf-ngtcp2-proxy.h lib/vquic/cf-ngtcp2.h
    lib/vquic/cf-quiche.h lib/vquic/vquic-tls.h lib/vquic/vquic_int.h
    lib/vtls/apple.h lib/vtls/hostcheck.h lib/vtls/schannel_int.h)
file(GLOB curl_api RELATIVE "${curl_root}" "${curl_root}/include/curl/*.h")
list(REMOVE_ITEM curl_api include/curl/stdcheaders.h)
package(curl base:curl "curl + ISC + embedded notices" KIT NEEDS "mbedtls@3.6.7,zlib@1.4" ENTRY include/curl/curl.h
    SOURCES ${curl_c} HEADERS lib/Makefile.inc ${curl_api} ${curl_h}
    NOTICE "Commander HTTPS profile. Build with mbedtls and zlib via lmx-dev/libraries/install/https/build.sh.")
