/* Си плюс-минус. Перевод и проверка одной страницы из Кнопкиной тетради.
   cc -std=c99 Save.c -o save
   ./save < Save.txt
   Установка для испытаний существует только в памяти этой программы. */

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>

/* В начале полива сохраним показание и дадим импульс заданной длины.
   После закрытия крана вычислим одно выражение и запишем результат. */
typedef enum { SAVED, SCALES } Source;

typedef struct {
    int seconds;
    Source left;
    char operation;
    Source right;
} Order;

/* ch всегда содержит первый ещё не разобранный символ либо EOF. */
static int ch;
static int line = 1;

static void next(void) {
    if (ch == '\n') ++line;
    ch = getchar();
    if (ferror(stdin)) {
        perror("Ошибка чтения");
        exit(EXIT_FAILURE);
    }
}

static void skip_spaces(void) {
    while (isspace(ch)) next();
}

static void expected(const char *what) {
    fprintf(stderr, "В строке %d ожидалось %s.\n", line, what);
    exit(EXIT_FAILURE);
}

static void take(const char *token) {
    skip_spaces();
    for (const char *p = token; *p; ++p) {
        if (ch != *p) expected(token);
        next();
    }
    if (isalpha(token[0]) && (isalnum(ch) || ch == '_')) expected(token);
}

static int duration(void) {
    skip_spaces();
    if (!isdigit(ch)) expected("число секунд");
    int seconds = 0;
    while (isdigit(ch)) {
        seconds = 10 * seconds + (ch - '0');
        if (seconds > 3600) expected("время до 3600 секунд включительно");
        next();
    }
    if (seconds == 0) expected("положительное время");
    take("s");
    return seconds;
}

/* Оба слагаемых или оба участника вычитания обязаны быть массами.
   Секунды, например, в это выражение попасть не могут. */
static Source mass(void) {
    skip_spaces();
    if (ch == 'b') {
        take("before");
        return SAVED;
    }
    if (ch != 'r') expected("before или read(tank)");
    take("read"); take("("); take("tank"); take(")");
    return SCALES;
}

static Order translate(void) {
    Order order;
    next();
    take("on"); take("start"); take("{");
    take("before"); take("=");
    if (mass() != SCALES) expected("первое показание весов");
    take(";");
    take("pulse"); take("("); take("valve"); take(",");
    order.seconds = duration();
    take(")"); take(";"); take("}");

    take("on"); take("closed"); take("{");
    take("log"); take("(");
    order.left = mass();
    skip_spaces();
    if (ch != '+' && ch != '-') expected("действие + или -");
    order.operation = (char)ch;
    next();
    order.right = mass();
    take(")"); take(";"); take("}");
    skip_spaces();
    if (ch != EOF) expected("окончание программы");
    return order;
}

static void print_order(Order order) {
    const char *names[] = { "запись на дощечке", "показание весов" };
    puts("При пуске");
    puts("  1. Записать показание весов на дощечке.");
    printf("  2. Замкнуть контакты реле на %d с.\n", order.seconds);
    puts("После закрытия крана и остановки весов");
    printf("  3. Занести в журнал (%s %c %s).\n",
           names[order.left], order.operation, names[order.right]);
}

/* Подадим два извещения. Заранее известны только показания весов.
   Расход по времени открытия крана мы здесь не моделируем. */
static void test(Order order, int initial, int final) {
    int kg[2];
    kg[SCALES] = initial;
    kg[SAVED] = kg[SCALES];

    kg[SCALES] = final;
    int left = kg[order.left];
    int right = kg[order.right];
    int result = order.operation == '+' ? left + right : left - right;
    printf("В журнале получилось %d %c %d = %d кг.\n",
           left, order.operation, right, result);
}

int main(void) {
    Order order = translate();
    print_order(order);
    test(order, 80, 77);
    return 0;
}
