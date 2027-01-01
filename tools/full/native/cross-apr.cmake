# APR's configure executes probes on the native profile. These cache answers
# describe Linux RV64 with musl and are deliberately limited to that target.
if(NOT LMX_PORT_DIAGNOSTIC OR NOT CMAKE_CROSSCOMPILING OR
        NOT CMAKE_SYSTEM_NAME STREQUAL "Linux" OR NOT CMAKE_SYSTEM_PROCESSOR STREQUAL "riscv64")
    return()
endif()

function(full_rv64_apr)
    include(ExternalProject)
    find_package(Threads REQUIRED)
    find_program(_make NAMES gmake make REQUIRED)
    find_program(_ar NAMES llvm-ar REQUIRED)
    find_program(_ranlib NAMES llvm-ranlib REQUIRED)
    get_filename_component(_compact "${CMAKE_CURRENT_LIST_DIR}/../../../third_party/lmx_c99_compact" ABSOLUTE)
    set(_vendor "${_compact}/vendor")
    set(_platform "${_compact}/extensions/platform_extra")
    set(_out "${CMAKE_CURRENT_BINARY_DIR}/rv-apr")
    set(_apr "${_out}/apr-install")
    set(_apu "${_out}/apu-install")
    set(_expat "${_out}/expat-input")
    file(MAKE_DIRECTORY "${_apr}/include/apr-1" "${_apu}/include/apr-1"
        "${_expat}/lib" "${_expat}/include")
    execute_process(COMMAND sh "${_vendor}/apr/build/config.guess"
        OUTPUT_VARIABLE _build OUTPUT_STRIP_TRAILING_WHITESPACE COMMAND_ERROR_IS_FATAL ANY)
    set(_host "--build=${_build}" --host=riscv64-linux-musl)
    set(_env "${CMAKE_COMMAND}" -E env "CC=${CMAKE_C_COMPILER}"
        "AR=${_ar}" "RANLIB=${_ranlib}"
        "CFLAGS=-Os -std=c99 -fPIC -D_GNU_SOURCE -Wno-strict-prototypes")

    # musl implements POSIX strerror_r, including when _GNU_SOURCE is set.
    # The other answers cover Linux kernel APIs and pthread mutex properties.
    ExternalProject_Add(full_rv_apr_build
        SOURCE_DIR "${_vendor}/apr" BINARY_DIR "${_out}/apr-build"
        DOWNLOAD_COMMAND "" UPDATE_COMMAND "" PATCH_COMMAND ""
        CONFIGURE_COMMAND ${_env} ac_cv_file__dev_zero=yes ac_cv_strerror_r_rc_int=yes
            apr_cv_process_shared_works=yes apr_cv_mutex_robust_shared=yes
            apr_cv_mutex_recursive=yes apr_cv_tcp_nodelay_with_cork=yes
            apr_cv_epoll=yes apr_cv_epoll_create1=yes apr_cv_accept4=yes
            apr_cv_dup3=yes apr_cv_sock_cloexec=yes
            sh <SOURCE_DIR>/configure ${_host} "--prefix=${_apr}" --disable-shared
            --enable-static --enable-dso --enable-threads --enable-ipv6 --disable-pool-debug
        BUILD_COMMAND "${_make}" -j2
        INSTALL_COMMAND "${_make}" install
        BUILD_BYPRODUCTS "${_apr}/lib/libapr-1.a")
    add_library(lmx_apr STATIC IMPORTED GLOBAL)
    set_target_properties(lmx_apr PROPERTIES
        IMPORTED_LOCATION "${_apr}/lib/libapr-1.a"
        INTERFACE_INCLUDE_DIRECTORIES "${_apr}/include/apr-1"
        INTERFACE_COMPILE_DEFINITIONS _GNU_SOURCE
        INTERFACE_LINK_LIBRARIES "Threads::Threads;${CMAKE_DL_LIBS}")
    add_dependencies(lmx_apr full_rv_apr_build)
    add_library(LMX::apr ALIAS lmx_apr)

    # Reuse the reviewed C99 callback adaptation and the target Expat archive.
    include("${_platform}/prepare_views.cmake")
    lmx_platform_c99_view(apr-util "${_vendor}/apr-util" "${_out}/apu-source")
    configure_file("${_vendor}/expat/lib/expat.h" "${_expat}/include/expat.h" COPYONLY)
    configure_file("${_vendor}/expat/lib/expat_external.h" "${_expat}/include/expat_external.h" COPYONLY)
    add_custom_target(full_rv_apu_expat
        COMMAND "${CMAKE_COMMAND}" -E copy_if_different "$<TARGET_FILE:LMX::expat>"
            "${_expat}/lib/libexpat.a"
        DEPENDS LMX::expat)
    ExternalProject_Add(full_rv_apu_build
        DEPENDS full_rv_apr_build full_rv_apu_expat
        SOURCE_DIR "${_out}/apu-source" BINARY_DIR "${_out}/apu-build"
        DOWNLOAD_COMMAND "" UPDATE_COMMAND "" PATCH_COMMAND ""
        CONFIGURE_COMMAND ${_env} sh <SOURCE_DIR>/configure ${_host} "--prefix=${_apu}"
            "--with-apr=${_apr}" "--with-expat=${_expat}" --disable-util-dso
            --without-ldap --without-crypto --without-pgsql --without-mysql --without-sqlite3
            --without-sqlite2 --without-oracle --without-odbc --without-gdbm --without-ndbm
            --without-berkeley-db --with-dbm=sdbm
        BUILD_COMMAND "${_make}" -j2
        INSTALL_COMMAND "${_make}" install
        BUILD_BYPRODUCTS "${_apu}/lib/libaprutil-1.a")
    add_library(lmx_apr_util STATIC IMPORTED GLOBAL)
    set_target_properties(lmx_apr_util PROPERTIES
        IMPORTED_LOCATION "${_apu}/lib/libaprutil-1.a"
        INTERFACE_INCLUDE_DIRECTORIES "${_apu}/include/apr-1"
        INTERFACE_LINK_LIBRARIES "LMX::apr;LMX::expat")
    add_dependencies(lmx_apr_util full_rv_apu_build)
    add_library(LMX::apr_util ALIAS lmx_apr_util)
    target_link_libraries(lmx_c99_all INTERFACE LMX::apr_util)
endfunction()
full_rv64_apr()
