# libsodium 1.0.22 как пакет sodium (mac-haiku, 24 декабря 2026)

Портативные (ref) исходники libsodium из vendor собираются TinyCC на этом Mac и линкуются с проверкой прав (`docs/com.mtk.map/rights`). Вендорские файлы не меняются.

## Что здесь

- `sodium.lm2` — модуль пакета в форме `lmx-dev/libraries/sqlite`: метод `init` = `sodium_init`. Синтаксис службы: accepted, 0 диагностик.
- `sodium.sources` — 46 портативных файлов, пути от папки библиотек (`third_party/lmx_c99_compact/vendor`). Группы: A — 29 файлов, B — 15, C — 2 (см. ниже).
- `include/sodium/version.h` — наш `version.h` по `version.h.in` с значениями configure 1.0.22 (библиотека 26.4, полная библиотека). Остальное совпадает с шаблоном.
- `build.sh` — сборка TinyCC: библиотека и программа с ключами строки mac из `lmx.build`.
- `run_rights_sodium.sh` — проверка прав: переводит официальный продукт (`access.lm2`, `sodium.lm2`, `check/check.lm2`), собирает с libsodium и запускает.
- `ACCEPTANCE-ROWS.tsv` — строка для таблицы. Пока это не строка драйвера: её файл лежит в `docs/`, а драйвер читает `tests/`.

## Результаты

- `delegation OK`, `sodium OK`, exit 0 (`run_rights_sodium.sh`, набор defines по умолчанию).
- Компиляция: 46 файлов TinyCC, 0 отказов, 0 предупреждений; линковка без ошибок.
- Три сборки с разными defines (только `CONFIGURED`; с выделением памяти и `NATIVE_LITTLE_ENDIAN`; набор по умолчанию) дают побайтно одинаковый вывод пробы: XChaCha20-Poly1305, ChaCha20, Argon2id, BLAKE2b, Poly1305.
- Внешние векторы, не из vendor — совпало 4 из 4:
  - Poly1305, RFC 8439 §2.5.2 (тег);
  - HChaCha20, draft-irtf-cfrg-xchacha-03 §2.2.1 (подключ);
  - XChaCha20-Poly1305, draft-irtf-cfrg-xchacha-03 Приложение A.1 (тег; он считается по шифротексту, так что проверяет весь путь ChaCha20 → Poly1305);
  - BLAKE2b-512("abc"), сверено с `hashlib` из Python (он совпадает и с RFC 7693).
- Векторов и тестов самой библиотеки в репозитории нет: в `vendor/libsodium/test/` есть только `Makefile.in`. Их не запускали.
- Не проверено внешне: Argon2id — в API нет вектора без `secret`/`ad`, а на Mac нет внешней реализации (нет модулей `nacl`, `argon2`, `cryptography`, `Crypto`). ChaCha20 отдельно не сверен, но покрыт тегом XChaCha.

## Почему 46 файлов

- **A (29):** core, runtime, utils, version, codecs; randombytes; verify; xchacha20poly1305; chacha20 и crypto_stream; hchacha20; poly1305 (donna); blake2b (ref); crypto_generichash; crypto_pwhash с argon2 (ref, encoding, core, blake2b-long, argon2id, argon2i).
- **B (15):** выбор реализаций, который вызывает `sodium_init` (core.c): aegis128l, aegis256, ipcrypt, curve25519, salsa20 — с их soft- и ref-файлами; xsalsa20 и hsalsa20, которые называет crypto_stream.c. `sodium.lm2` этих семейств не вызывает, но линкеру без них `sodium_init` не собрать.
- **C (2):** softaes (для aegis) и ed25519 ref10 (для базовой точки X25519).

## Defines

- По умолчанию (`build.sh`): `CONFIGURED=1`, `HAVE_MMAP`, `HAVE_MPROTECT`, `HAVE_MLOCK`, `HAVE_SYS_MMAN_H`, `HAVE_POSIX_MEMALIGN`, `HAVE_SYSCONF`. Все они истинны для macOS. Без выделения памяти `sodium_malloc` сводится к голому `malloc` (utils.c, строки 596–600): нет охранных страниц и `mlock`.
- Не заданы: `NATIVE_LITTLE_ENDIAN` (портативный путь; с ним вывод тот же), `HAVE_TI_MODE` (donna32 и fe_25_5), `HAVE_WEAK_SYMBOLS` (слабый атрибут TinyCC не даёт), `HAVE_INLINE_ASM`, все `HAVE_AMD64_ASM`, AVX и NEON (не портативные).

## Оговорки TinyCC

- `export.h` удаляет `__attribute__` для компиляторов, которые не GCC и не clang. Поэтому `CRYPTO_ALIGN` здесь не даёт выравнивания. Векторы от этого не меняются.
- randombytes на этой сборке читает `/dev/urandom` (проверено препроцессором). Ветка arc4random для macOS выбирается по `__ENVIRONMENT_MAC_OS_X_VERSION_MIN_REQUIRED__`, которого TinyCC не задаёт. `/dev/urandom` тоже системный CSPRNG, но не arc4random.

## Не сделано

- Порты (`mixamanager/ports`) не входят ни в одну проверку, а `<november.h>` в репозитории нет. Ничего из них не собиралось.
- Строка таблицы не готова к драйверу: нужны тест в `tests/` и пакет в `LMX_PACKAGES`.

## Команда

```bash
sh dev/k3-work/mac-haiku/libraries/sodium/run_rights_sodium.sh build/mac-haiku/tool-c81693b3d/b "$W"
```

Ожидаемо: `delegation OK`, `sodium OK`, `rights check with libsodium: exit 0`.
