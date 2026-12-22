// Два опыта Сэйва на земном C++17. Показания весов и время звонка.

#include <cstdio>

// 1. Весы. Что мы сохранили к началу полива?
void weigh_tank() {
    int reading = 80;
    const int before = reading;
    const int& live = reading;

    reading = 77;
    std::printf("Сохранили число. Расход %d кг.\n", before - reading);
    std::printf("Сохранили ссылку. Расход %d кг.\n", live - reading);
}

// 2. Будильник. Моменты отсчитаны от одной и той же полуночи.
// Для опыта нам достаточно целых минут.
struct Time {
    int minutes_since_midnight;
};

struct Interval {
    int minutes;
};

constexpr Time operator+(Time when, Interval how_long) {
    return Time{when.minutes_since_midnight + how_long.minutes};
}

constexpr Time operator-(Time when, Interval how_long) {
    return Time{when.minutes_since_midnight - how_long.minutes};
}

constexpr Interval operator-(Time end, Time start) {
    return Interval{end.minutes_since_midnight - start.minutes_since_midnight};
}

void show(Time when) {
    const int minutes = when.minutes_since_midnight;
    std::printf("%d:%02d\n", minutes / 60, minutes % 60);
}

int main() {
    weigh_tank();

    constexpr Time now{7 * 60 + 35};
    constexpr Interval flight{30};
    constexpr Interval warning{20};

    constexpr Time closest = now + flight;
    constexpr Time alarm = closest - warning;
    constexpr Interval sleep = alarm - now;

    static_assert(closest.minutes_since_midnight == 8 * 60 + 5);
    static_assert(alarm.minutes_since_midnight == 7 * 60 + 45);
    static_assert(sleep.minutes == 10);

    // Снимите два знака комментария со следующей строки и повторите перевод.
    // show(alarm + closest);

    std::printf("Наибольшее сближение в ");
    show(closest);
    std::printf("Звонок в ");
    show(alarm);
    std::printf("Осталось спать %d минут.\n", sleep.minutes);
}
