# Приведение прямо в аргументе C-функции (repro для Astra-2, Ц5)

Строки: `cast_direct.lm2` (приведение прямо в вызове) и `cast_place.lm2` (контроль: приведение сначала в место).
Ожидание для обоих путей переводчика (DIRECT) — `0`: `fstat(1, …)` на stdout возвращает 0.

Вместо сокетов взята `c.fstat` (аргумент `struct stat *`, тип `CheckStat` из `lmx-dev/libraries/check/pty/check_pty.h`):
структура `CheckUname` (больше `CheckStat`) приводится к `CheckStat`, так что буфер не переполняется.

## Запуск (WSL, из корня репозитория, после окончания прогона книг)

    TOOL=<инструмент> CC=/tmp/k3-haiku-otherwise/shims/cc ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 \
      python3 -B dev/k3-work/haiku/cast-arg/cast_probe.py --keep <папка-вывода> cast_direct.lm2 cast_place.lm2

Печатает по строке на программу: имя, путь DIRECT, путь LETTER. В `<папка-вывода>/cast_direct/bin/lmx.c`
остаётся C, который переводчик сделал для пути LETTER: там видна обёртка вызова `fstat` и тип её параметров.

## Что смотреть

- Ошибка: на пути LETTER TinyCC отказывает в обёртке («incompatible pointer type»), в обёртке второй параметр
  `CheckUname **` (тип операнда `@u` со звездой) вместо `CheckStat *` (тип, который говорит приведение).
- Контроль `cast_place`: тот же вызов с местом — обёртка верна, путь LETTER даёт значение или ответ словами.
- Оба набора прогонов — на инструменте 223 (`b194e2387`) и на 224 (`a705e6c4e`, копия `/tmp/k3-haiku-224-tool/lmx`).

## Результат (26 декабря, после окончания книг)

- Инструмент 224: копия `a705e6c4e` (sha256 lmx `6a89d40425a7`). Инструмент 223: пересобран gcc из seed `b194e2387`
  (`seed/linux/lmx.c`, `lmx.lmx`, `lmx.build`; sha256 lmx `f9a175324c68`).
- На обоих инструментах `cast_direct` на пути переводчика (DIRECT) — ошибка TinyCC «assignment from incompatible pointer type»
  (223: `lmx.c:108185`, 224: `lmx.c:155538`); на пути LETTER — «a place of this TYPE is not interpreted yet: c.CheckUname».
- Причина видна в C: строка C-вызова объявляет второй аргумент как `@c.CheckUname` (тип операнда `@u`), а приведение говорит
  `@c.CheckStat`; обёртка приводит аргумент к `CheckUname **`. В теле вызов верный: `fstat(1, (CheckStat *)&u)`.
- `cast_place` (контроль): строка объявляет `@c.CheckStat`, обёртка `CheckStat **` — на обоих инструментах 0 на пути DIRECT.
- Сохранённый C: `/tmp/k3-haiku-cast/{223,224}/<строка>/{direct,letter}/bin/lmx.c` (WSL).
