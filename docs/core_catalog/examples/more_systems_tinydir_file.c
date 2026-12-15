#include <assert.h>
#include <stdio.h>
#include "tinydir.h"
#include <string.h>

int main(void) {
    FILE *output = fopen("report.csv", "wb");
    assert(output);
    assert(fputs("name,value\n", output) >= 0);
    assert(fclose(output) == 0);
    tinydir_file file;
    assert(tinydir_file_open(&file, "report.csv") == 0);
    assert(file.is_reg && !file.is_dir);
    assert(strcmp(file.name, "report.csv") == 0 && strcmp(file.extension, "csv") == 0);
    assert(remove("report.csv") == 0);
    puts("file = report.csv; extension = csv");
    return 0;
}
