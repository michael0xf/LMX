# Fortran 2008 · ISO_C_BINDING

Build in the directory containing the native library. On Linux run

    gfortran -std=f2008 fortran/lmx.f90 fortran/example.f90 -L. -llmx -Wl,-rpath,'$ORIGIN' -o example
    ./example

На macOS уберите аргумент с rpath, в MinGW используйте liblmx.dll.a рядом с lmx.dll.
Модуль объявляет все 34 функции ABI 1, включая загрузчик. Для указателей
используйте c_loc от объекта с TARGET или c_null_ptr. Передавайте длину
в байтах как integer(c_size_t), к именам полей добавляйте c_null_char.
После изменения документа получите поле повторно. Освободите значения
через lmx_release и закройте контекст через lmx_close.

Regenerate from this kit with python3 fortran/generate.py lmx.h lmx_loader.h.
