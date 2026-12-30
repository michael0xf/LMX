cmake_minimum_required(VERSION 3.22)
project(lmx_commander_android C)

set(GUI ${CMAKE_CURRENT_SOURCE_DIR}/../gui)
set(NATIVE ${CMAKE_CURRENT_SOURCE_DIR}/..)
set(VENDOR ${CMAKE_CURRENT_SOURCE_DIR}/../../../../../third_party/lmx_c99_compact/vendor)

add_library(SDL3 SHARED IMPORTED)
set_target_properties(SDL3 PROPERTIES IMPORTED_LOCATION ${SDL3_LIB})

file(GLOB VTERM_SRC ${VENDOR}/libvterm/src/*.c)
add_library(main SHARED
    smoke_main.c
    stubs.c
    ${GUI}/port_sdl.c
    ${CMAKE_CURRENT_SOURCE_DIR}/font_android.c
    ${VTERM_SRC}
)

target_include_directories(main PRIVATE
    ${GUI}
    ${NATIVE}
    ${CMAKE_CURRENT_SOURCE_DIR}/generated
    ${SDL3_INCLUDE}
    ${VENDOR}/stb
    ${VENDOR}/libvterm/include
    ${VENDOR}/libvterm/src
)

target_compile_definitions(main PRIVATE
    NC_GUI
    NC_FONT_BUILD
)

target_compile_options(main PRIVATE -std=c99 -Os -fPIC)
target_link_libraries(main PRIVATE SDL3 android log m dl)
