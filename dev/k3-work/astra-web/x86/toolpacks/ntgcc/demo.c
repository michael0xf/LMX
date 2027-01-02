/* Build an EXE, a DLL and an independently linked consumer of that DLL. */
#if defined(BUILD_DLL)
__declspec(dllexport) int times_seven(int value) { return value * 7; }
#elif defined(USE_DLL)
__declspec(dllimport) int times_seven(int);
int main(void) { return times_seven(6) == 42 ? 0 : 1; }
#else
#include <stdio.h>
#include <string.h>
int main(void) {
    char text[32];
    if (sprintf(text, "%d", 6 * 7) != 2 || strcmp(text, "42")) return 1;
    puts("C executable OK");
    return 0;
}
#endif
