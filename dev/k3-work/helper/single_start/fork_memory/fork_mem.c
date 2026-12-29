/* fork_mem.c (helper, 26 December 2026): the memory of N children after fork, when the parent holds a graph of MIB mebibytes.
 * mode 0: the children only read every page (shared until written); mode 1: every child writes every page (the collector's marks).
 * The number that counts is the proportional set size (PSS) of the parent and the children: a page shared by k processes counts 1/k.
 * usage: fork_mem N MODE   prints: children N, mode M, pss_total_MiB, rss_sum_MiB */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

#define MIB (1024UL * 1024UL)
#define GRAPH_MIB 360UL

static double pss_mib(pid_t pid, double *rss_out) {
    char path[64], line[256];
    double pss_kb = 0.0, rss_kb = 0.0;
    snprintf(path, sizeof path, "/proc/%d/smaps_rollup", (int)pid);
    FILE *f = fopen(path, "r");
    if (!f) return 0.0;
    while (fgets(line, sizeof line, f)) {
        double v;
        if (sscanf(line, "Pss: %lf", &v) == 1) pss_kb = v;
        if (sscanf(line, "Rss: %lf", &v) == 1) rss_kb = v;
    }
    fclose(f);
    *rss_out = rss_kb / 1024.0;
    return pss_kb / 1024.0;
}

int main(int argc, char **argv) {
    int n = argc > 1 ? atoi(argv[1]) : 3;
    int mode = argc > 2 ? atoi(argv[2]) : 1;
    size_t size = GRAPH_MIB * MIB;
    char *graph = malloc(size);
    if (!graph) return 2;
    memset(graph, 1, size);
    pid_t kids[16];
    for (int i = 0; i < n && i < 16; i++) {
        pid_t pid = fork();
        if (pid == 0) {
            volatile char sink = 0;
            for (size_t k = 0; k < size; k += 4096) {
                if (mode == 1) graph[k] = (char)i; else sink += graph[k];
            }
            pause();
            _exit(0);
        }
        kids[i] = pid;
    }
    sleep(3);                                  /* the children have touched their pages */
    double pss = 0.0;
    double rss_sum = 0.0, rss_parent = 0.0, rss_k;
    pss_mib(getpid(), &rss_parent);
    rss_sum = rss_parent;
    for (int i = 0; i < n && i < 16; i++) {
        pss += pss_mib(kids[i], &rss_k);
        rss_sum += rss_k;
    }
    printf("children %d, mode %d, pss_total_MiB %.1f, rss_sum_MiB %.1f\n", n, mode, pss, rss_sum);
    for (int i = 0; i < n && i < 16; i++) kill(kids[i], 9);
    for (int i = 0; i < n && i < 16; i++) waitpid(kids[i], NULL, 0);
    return 0;
}
