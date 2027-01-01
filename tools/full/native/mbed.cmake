# Both upstream driver archives otherwise contain empty translation units.
# Everest changes the ECDH context layout. Compile the five static targets
# and all users of their headers (including curl and libssh2) consistently.
if(TARGET mbedcrypto)
    foreach(_tls IN ITEMS mbedcrypto mbedx509 mbedtls everest p256m)
        target_compile_definitions(${_tls} PUBLIC
            MBEDTLS_ECDH_VARIANT_EVEREST_ENABLED
            MBEDTLS_PSA_P256M_DRIVER_ENABLED)
    endforeach()
    unset(_tls)
    # Only the generated KreMLin headers require compiler-specific integer
    # types. Preserve upstream's native/portable choice and strict C99 for
    # the source files and every consumer.
    get_target_property(_everest_src everest SOURCE_DIR)
    target_include_directories(everest SYSTEM PRIVATE
        "${_everest_src}/include/everest"
        "${_everest_src}/include/everest/kremlib")
    unset(_everest_src)
endif()
