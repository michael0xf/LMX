#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <libpq-fe.h>

int main(void)
{
    char *error = NULL;
    PQconninfoOption *options = PQconninfoParse("host=localhost dbname=example user=reader", &error);
    PQconninfoOption *option;
    int database_found = 0, user_found = 0;
    assert(options != NULL && error == NULL);
    for (option = options; option->keyword != NULL; ++option) {
        if (strcmp(option->keyword, "dbname") == 0) database_found = option->val != NULL && strcmp(option->val, "example") == 0;
        if (strcmp(option->keyword, "user") == 0) user_found = option->val != NULL && strcmp(option->val, "reader") == 0;
    }
    assert(database_found && user_found);
    PQconninfoFree(options);
    options = PQconninfoParse("unknown_example_option=1", &error);
    assert(options == NULL && error != NULL);
    PQfreemem(error);
    puts("PostgreSQL settings: database example, user reader; invalid option rejected");
    return 0;
}
