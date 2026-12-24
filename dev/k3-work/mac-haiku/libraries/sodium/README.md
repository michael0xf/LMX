# libsodium 1.0.22 как пакет sodium (mac-haiku, 24 декабря 2026)

Портативные (ref) исходники libsodium из vendor собираются TinyCC на этом Mac и линкуются с проверкой прав (`docs/com.mtk.map/rights`) и с программой векторов. Вендорские файлы не меняются.

## Что здесь

- `sodium.lm2` — модуль пакета в форме `lmx-dev/libraries/sqlite`: метод `init` = `sodium_init`. Синтаксис службы: accepted, 0 диагностик.
- `sodium.sources` — 46 портативных файлов, пути от папки библиотек (`third_party/lmx_c99_compact/vendor`). Группы: A — 29 файлов, B — 15, C — 2 (см. ниже).
- `sodium.defines` — defines сборки строками по платформам, как `lmx.build`: строки `default.`, `win.`, `mac.`, `linux.`. `build.sh` берёт строку своей платформы.
- `include/sodium/version.h` — наш `version.h` по `version.h.in` с значениями configure 1.0.22 (библиотека 26.4, полная библиотека). Остальное совпадает с шаблоном.
- `build.sh` — сборка TinyCC: библиотека и программа с ключами строки mac из `lmx.build`.
- `run_rights_sodium.sh` — проверка прав: переводит официальный продукт (`access.lm2`, `sodium.lm2`, `check/check.lm2`), собирает с libsodium и запускает.
- `programs/sodium_vectors.lm2` — векторы в L2 (LMX) через модуль `Sodium`, 13 проверок; `programs/sodium_vectors.sources` — тот же список, что `sodium.sources` (копия; см. «Не сделано»).
- `run_vectors.sh` — перевод программы векторов инструментом, сборка с libsodium и запуск.
- `programs/sodium_threads.c` и `run_threads.sh` — гонка первого `sodium_init` из нескольких потоков: много процессов, с `HAVE_PTHREAD` и без.
- `ACCEPTANCE-ROWS.tsv` — строки для таблицы: `sodium_rights` и `sodium_vectors`. Пока это не строки драйвера: файл прав лежит в `docs/`, а пакет — в этой папке, а не в `LMX_PACKAGES`.

## Результаты

- `delegation OK`, `sodium OK`, exit 0 (`run_rights_sodium.sh`, строка mac из `sodium.defines`).
- `sodium_vectors`: exit 0 — все 13 проверок совпали. Отрицательные контроли: изменение ожидаемого значения проверки 3 даёт exit 3, проверки 12 — exit 12. Значит, проверки исполняются.
- Проверка 13 — защита страниц у `sodium_malloc`: `sodium_mprotect_readonly` и `sodium_mprotect_readwrite` дают 0. Контроль: сборка без `HAVE_MMAP`, `HAVE_MPROTECT` и `HAVE_POSIX_MEMALIGN` даёт exit 13, то есть на обычном malloc проверка падает.
- Гонка первого `sodium_init` из 8 потоков (`run_threads.sh`, 500 процессов на сборку): с `HAVE_PTHREAD` — 0 ненормальных завершений; без него — 119 из 500, все SIGABRT (exit 134). Нулевой результат не доказывает отсутствие гонки, это только число прогонов; ненулевой — доказывает её наличие.
- Компиляция: 46 файлов TinyCC, 0 отказов, 0 предупреждений; линковка без ошибок.
- Сборка строки mac даёт побайтно тот же вывод пробы, что и сборки с другими наборами defines: XChaCha20-Poly1305, ChaCha20, Argon2id, BLAKE2b, Poly1305.
- Внешние значения, не из vendor, совпали:
  - Poly1305, RFC 8439 §2.5.2 (тег) — проверка 3;
  - HChaCha20, draft-irtf-cfrg-xchacha-03 §2.2.1 (подключ) — проверка 4;
  - XChaCha20-Poly1305, draft Приложение A.1 (тег; он считается по шифротексту, так что проверяет весь путь ChaCha20 → Poly1305) — проверка 5;
  - BLAKE2b-512("abc"), RFC 7693 (сверено с `hashlib`) — проверка 6.
- Argon2id проверен контрольными значениями opus (libsodium 1.0.18, Ubuntu): три хэша (проверки 7–9), проверка строки `$argon2id$…` с верным и неверным паролем (проверки 10–11), XChaCha20-Poly1305 с текстом «Микс» (проверка 12). Версии opus на `main` с векторами пока нет; по ней оговорку поправить после её появления.
- Векторов и тестов самой библиотеки в репозитории нет: в `vendor/libsodium/test/` есть только `Makefile.in`. Их не запускали.

## Defines (`sodium.defines`)

- `default.` и `win.` — `CONFIGURED=1` и только он. Для Windows строка не проверена: этот Mac не Windows.
- `mac.` — `CONFIGURED=1`, `HAVE_MMAP`, `HAVE_MPROTECT`, `HAVE_MLOCK`, `HAVE_SYS_MMAN_H`, `HAVE_POSIX_MEMALIGN`, `HAVE_SYSCONF`, `HAVE_PTHREAD`. Все истинны для macOS и проверены здесь (см. результаты).
- `linux.` — то же и `HAVE_MADVISE`. Не запущено: этот Mac не linux.
- Не заданы ни в одной строке: `NATIVE_LITTLE_ENDIAN` (портативный путь; с ним вывод тот же), `HAVE_TI_MODE` (donna32 и fe_25_5), `HAVE_WEAK_SYMBOLS` (слабый атрибут TinyCC не даёт), `HAVE_INLINE_ASM`, все `HAVE_AMD64_ASM`, AVX и NEON (не портативные).
- Без `HAVE_MMAP`, `HAVE_MPROTECT`, `HAVE_POSIX_MEMALIGN` `sodium_malloc` сводится к голому `malloc` (utils.c, строки 596–600): нет охранных страниц и защиты страниц (проверка 13 падает).
- Без `HAVE_PTHREAD` `sodium_crit_enter` и `sodium_crit_leave` в core.c пусты; гонка первого `sodium_init` подтверждена (119 из 500).

## Почему 46 файлов

- **A (29):** core, runtime, utils, version, codecs; randombytes; verify; xchacha20poly1305; chacha20 и crypto_stream; hchacha20; poly1305 (donna); blake2b (ref); crypto_generichash; crypto_pwhash с argon2 (ref, encoding, core, blake2b-long, argon2id, argon2i).
- **B (15):** выбор реализаций, который вызывает `sodium_init` (core.c): aegis128l, aegis256, ipcrypt, curve25519, salsa20 — с их soft- и ref-файлами; xsalsa20 и hsalsa20, которые называет crypto_stream.c. `sodium.lm2` этих семейств не вызывает, но линкеру без них `sodium_init` не собрать.
- **C (2):** softaes (для aegis) и ed25519 ref10 (для базовой точки X25519).

## Оговорки TinyCC

- `export.h` удаляет `__attribute__` для компиляторов, которые не GCC и не clang. Поэтому `CRYPTO_ALIGN` здесь не даёт выравнивания. Векторы от этого не меняются.
- randombytes на этой сборке читает `/dev/urandom` (проверено препроцессором). Ветка arc4random для macOS выбирается по `__ENVIRONMENT_MAC_OS_X_VERSION_MIN_REQUIRED__`, которого TinyCC не задаёт. `/dev/urandom` тоже системный CSPRNG, но не arc4random.
- Windows (не проверено, проверит haiku): случайные байты берутся из `RtlGenRandom` (advapi32.dll); исходник просит её через `#pragma comment(lib, …)`. TinyCC, вероятно, этой строки не исполняет, поэтому при сборке для Windows advapi32 надо подключить явно.

## Не сделано

- Строки `linux.` и `win.` не запущены на своих платформах.
- Порты (`lmx_commander/ports`) не входят ни в одну проверку, а `<november.h>` в репозитории нет. Ничего из них не собиралось.
- `programs/sodium_vectors.sources` — копия `sodium.sources`. Как пакет `sqlite` отдаёт свой C (без списка рядом с программой), решает опус; см. сообщение.
- Строки таблицы ещё не строки драйвера: нужны пакет в `LMX_PACKAGES` и прогон через драйвер (сейчас прогон через скрипты этой папки).

## Команды

```bash
sh dev/k3-work/mac-haiku/libraries/sodium/run_rights_sodium.sh build/mac-haiku/tool-c81693b3d/b "$W"
sh dev/k3-work/mac-haiku/libraries/sodium/run_vectors.sh build/mac-haiku/tool-c81693b3d/b "$V"
sh dev/k3-work/mac-haiku/libraries/sodium/run_threads.sh "$T" 500
```

Ожидаемо: у первой — `delegation OK`, `sodium OK`, `rights check with libsodium: exit 0`; у второй — `sodium vectors: exit 0`; у третьей — 0 ненормальных завершений с `HAVE_PTHREAD` и больше нуля без него.
