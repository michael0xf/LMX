# A host mpicc in PATH cannot supply a target MPI. FindMPI's compile test
# alone can be a static-library try_compile on Android. Link an MPI-IO call.
include(CheckCSourceCompiles)
include(CMakePushCheckState)
# Avoid falling back to the host mpicc and host MPI directories, even when
# FindMPI would accept them during a static-library try_compile.
function(lmx_probe_target_mpi)
    cmake_push_check_state(RESET)
    set(CMAKE_REQUIRED_LIBRARIES mpi)
    set(CMAKE_TRY_COMPILE_TARGET_TYPE EXECUTABLE)
    check_c_source_compiles("#include <mpi.h>\nint main(int n,char **v) { return MPI_Init(&n,&v); }" LMX_MPI_LINKS)
    cmake_pop_check_state()
endfunction()
lmx_probe_target_mpi()
if(LMX_MPI_LINKS OR MPI_C_COMPILER OR MPI_C_LIBRARIES OR MPI_C_HEADER_DIR)
    find_package(MPI QUIET COMPONENTS C)
endif()
function(lmx_probe_target_mpi_io)
    cmake_push_check_state(RESET)
    set(CMAKE_TRY_COMPILE_TARGET_TYPE EXECUTABLE)
    set(CMAKE_REQUIRED_LIBRARIES MPI::MPI_C)
    check_c_source_compiles([=[
        #include <mpi.h>
        int main(int argc, char **argv) {
            MPI_File f;
            MPI_Init(&argc, &argv);
            MPI_File_open(MPI_COMM_WORLD, argv[0], MPI_MODE_RDONLY, MPI_INFO_NULL, &f);
            MPI_File_close(&f);
            return MPI_Finalize();
        }
    ]=] LMX_MPI_IO_LINKS)
    cmake_pop_check_state()
endfunction()
if(MPI_C_FOUND)
    lmx_probe_target_mpi_io()
endif()
if(MPI_C_FOUND AND LMX_MPI_IO_LINKS AND UNIX)
    set(LMX_TARGET_MPI_IO ON)
else()
    set(LMX_TARGET_MPI_IO OFF)
    if(NOT MPI_C_FOUND)
        set(_mpi_reason "target compiler cannot link the MPI C API (mpi.h + MPI_Init)")
    elseif(NOT LMX_MPI_IO_LINKS)
        set(_mpi_reason "target MPI lacks MPI_File_open / MPI_File_close")
    else()
        set(_mpi_reason "PnetCDF configure adapter needs POSIX target support")
    endif()
    message(STATUS "LMX target MPI-IO unavailable: ${_mpi_reason}")
endif()
set(LMX_HDF5_PARALLEL "${LMX_TARGET_MPI_IO}")

# ExternalProject does not forward the parent's toolchain. In particular,
# clang without an NDK toolchain builds host archives that nm can still read.
set(LMX_SCIENCE_TOOLCHAIN -DCMAKE_POSITION_INDEPENDENT_CODE=ON
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5)
foreach(key CMAKE_TOOLCHAIN_FILE CMAKE_SYSTEM_NAME CMAKE_SYSTEM_PROCESSOR
        CMAKE_SYSROOT CMAKE_C_COMPILER_TARGET CMAKE_AR CMAKE_RANLIB
        CMAKE_LINK_DEPENDS_USE_LINKER CMAKE_FIND_ROOT_PATH_MODE_LIBRARY
        CMAKE_FIND_ROOT_PATH_MODE_INCLUDE CMAKE_FIND_ROOT_PATH_MODE_PACKAGE
        ANDROID_ABI ANDROID_PLATFORM ANDROID_STL)
    if(DEFINED ${key} AND NOT "${${key}}" STREQUAL "")
        list(APPEND LMX_SCIENCE_TOOLCHAIN "-D${key}=${${key}}")
    endif()
endforeach()
if(NOT LMX_TARGET_MPI_IO)
    # netCDF must not discover the build machine's MPI after the target failed.
    list(APPEND LMX_SCIENCE_TOOLCHAIN -DCMAKE_DISABLE_FIND_PACKAGE_MPI=TRUE)
endif()
