/* An owner-selected Windows ConPTY fixture. A unique reply distinguishes
   program output from the console driver's own echo of the input line. */
#include <stdio.h>

int main(void) {
    char line[128];
    while (fgets(line, sizeof line, stdin)) {
        if (printf("reply:%s", line) < 0 || fflush(stdout)) return 1;
    }
    return ferror(stdin) != 0;
}
