# Run from the bundled vendor tree. The caller provides the compilation
# callback and target flags. Some hosts already supply zlib in local.a.
https_tls() {
    for src in mbedtls/library/*.c; do "$1" "$src"; done
}
https_inflate() {
    for name in adler32 crc32 inffast inflate inftrees zutil; do "$1" "zlib/$name.c"; done
}
https_curl() {
    transport_cc=$1
    shift
    for src in $(awk '/^LIB_.*CFILES =/ { inlist=1; next } inlist && /\.c( |$)/ {print $1} !/\\$/ { inlist=0 }' curl/lib/Makefile.inc); do
        "$transport_cc" "curl/lib/$src" -Icurl/include -Icurl/lib -DCURL_STATICLIB -DBUILDING_LIBCURL -DHAVE_CONFIG_H "$@"
    done
}
