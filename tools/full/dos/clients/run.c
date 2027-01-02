/* Each 8.3 EXE links a separate application. spawnl preserves redirected
   stdout so the host can compare every byte before accepting a batch. */
#include <stdio.h>
#include <process.h>

int main(void)
{
    FILE *list = fopen("TESTS.TXT", "r");
    if (!list) return 1;
    int bad = 0;
    unsigned id;
    while (fscanf(list, "%u", &id) == 1) {
        if (!id || id > 999) return 2;
        char name[9];
        sprintf(name, "T%03u.EXE", id);
        printf("T%03u ", id);
        fflush(stdout);
        int rc = spawnl(P_WAIT, name, name, (char *)NULL);
        if (rc) {
            bad++;
            printf(" ERROR=%d", rc);
        }
        putchar('\n');
        fflush(stdout);
    }
    fclose(list);
    printf("END %d\n", bad);
    return bad != 0;
}
