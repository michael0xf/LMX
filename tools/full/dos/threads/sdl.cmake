set(pkg "${CMAKE_CURRENT_LIST_DIR}/../../../../third_party/lmx_c99_compact")
include("${pkg}/extensions/platform_extra/prepare_views.cmake")
lmx_platform_c99_view(sdl3 "${pkg}/vendor/sdl3" "${CMAKE_CURRENT_BINARY_DIR}/sdl3")

# Keep these changes private to the DOS C99 view.
function(dos_replace path before after)
    set(file "${CMAKE_CURRENT_BINARY_DIR}/sdl3/src/${path}")
    file(READ "${file}" src)
    string(FIND "${src}" "${before}" found)
    if(found EQUAL -1)
        message(FATAL_ERROR "Unexpected SDL input in ${path}")
    endif()
    string(REPLACE "${before}" "${after}" src "${src}")
    file(WRITE "${file}" "${src}")
endfunction()
# The language information code is already conditional on HAVE_NL_LANGINFO.
dos_replace(time/unix/SDL_systime.c "#include <langinfo.h>" "/* DJGPP has no langinfo.h */")
# The DOS scheduler has a single scheduling policy and no user priorities.
set(thread thread/pthread/SDL_systhread.c)
dos_replace(${thread} "#ifdef SDL_PLATFORM_RISCOS"
    "#if defined(__DJGPP__)\n    return SDL_Unsupported();\n#elif defined(SDL_PLATFORM_RISCOS)")
dos_replace(${thread} "(SDL_ThreadID) thread->handle" "(SDL_ThreadID)(uintptr_t) thread->handle")
dos_replace(${thread} "(SDL_ThreadID)pthread_self()" "(SDL_ThreadID)(uintptr_t)pthread_self()")
# Get the real executable path from DJGPP instead of probing Linux procfs.
dos_replace(filesystem/unix/SDL_sysfilesystem.c
    "static char *GetExePath(void)\n{"
    "#include <crt0.h>\nstatic char *GetExePath(void)\n{\n    char path[PATH_MAX];\n    _fixpath(__crt0_argv[0], path);\n    return SDL_strdup(path);\n")
