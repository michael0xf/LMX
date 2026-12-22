# Справка: полная самосборка LMX на macOS

> Прежняя линия: её деревья и сценарии удалены 22 декабря 2026 года. Документ сохранён как история и к новой линии
> не применяется; новая линия начинается с `seed/linux/lmx.c` ([seed](../../seed/README.md)).

5 декабря 2026. Цель — тот же конвейер, что на Ubuntu/WSL и Windows после появления `seed/`, с поправками Apple clang/ld.

## Что считается полной самосборкой

Не «L1 → L2 → L3». Уровни языка — одно; поддерживаемая самосборка — **линия L2/s5**.

1. **Отпечаток** — `bash tools/build_from_seed.sh` (на Darwin берётся `seed/linux/`, компилятор — `tools/darwin_cc.sh`).
2. **Пять стадий** `lw_build.sh` (полный, не `--quick`): `build-self` → `build-runtime`(FE0) → `build-frontend-host` → `build-runtime`(hosted) → `build-graph`.
3. **Самопроверки ядра** — `lw_selftests.sh` (ожидание: 20/20).
4. **Широкий набор** — `run_lw_parts.sh` (четыре части; на машине ~8 ГБ следить за памятью).
5. **Фиксированная точка** — вторая полная сборка того же дерева с FE0 первой (`LABEL-g2`), затем `fixed_point_cmp.sh` (12 продуктов).
6. **Контроли Graph** — `run_controls_all.sh` (лёгкие шаги; ABI-stand нужен `lmx-dev`, на чистом Mac часто SKIPPED).

Обновление `seed/linux/` (`seed_refresh.sh`) на Mac **не делают** — см. [seed/README.md](../../seed/README.md#macos-darwin).

## Быстрый старт (чистый клон)

```bash
cd /path/to/LMX
git pull --ff-only origin main
export LM_CC="$PWD/tools/darwin_cc.sh" LMX_GCC="$LM_CC" CC="$LM_CC"

bash tools/build_from_seed.sh --label mac-seed-01
export LW_SEED_ENV="$PWD/build/seed-build/mac-seed-01/seed.env"
export LW_SEED_ONLY=1

# Полная s5 + самопроверки + широкий набор (без LW_SKIP_PARTS)
bash dev/leaf_writer/opus/l1/start_pf_s5.sh mac-s5-NN
```

Если памяти мало, сначала `LW_SKIP_PARTS=1`, затем отдельно:

```bash
# На Darwin пол пола в lw_graph_part.sh = 900 МБ (на Win/Linux 2500); переопределение: PART_FLOOR_MB=…
bash dev/leaf_writer/opus/l1/run_lw_parts.sh mac-s5-NN
```

На машине ~8 ГБ широкий набор может упереться в память: смотри `PART-REFUSED` / watchdog в `*-part*.out`.

## Фиксированная точка (g2)

Не ставить `LW_SEED_ONLY=1` целиком — иначе FE0 снова возьмётся из отпечатка. Нужен FE0 **первой** сборки:

```bash
export LW_SEED_ENV="$PWD/build/seed-build/mac-seed-01/seed.env"
export LW_SEED_ONLY=BASE,T1,RT0,B
export LW_FE0="$PWD/build/opus-lw/stage-mac-s5-NN/opus-mac-s5-NN-feh01/l2trans.exe"
export LM_CC="$PWD/tools/darwin_cc.sh" LMX_GCC="$LM_CC" CC="$LM_CC"

bash dev/leaf_writer/opus/l1/lw_build.sh mac-s5-NN-g2 build/opus-lw/tree-src-mac-s5-NN
bash dev/leaf_writer/opus/l1/lw_selftests.sh mac-s5-NN-g2
bash dev/pointer_forms/coder/p2911/fixed_point_cmp.sh \
  build/opus-lw/stage-mac-s5-NN mac-s5-NN \
  build/opus-lw/stage-mac-s5-NN-g2 mac-s5-NN-g2
```

Сравнение — Mach-O с Mach-O на этой же машине (не с ELF `PRODUCTS.tsv` linux-сида).
`fixed_point_cmp.sh` считает `EQUAL-EXCEPT-MACHO-LINK`, если отличаются только `LC_UUID` и ad-hoc code signature (как PE link-stamp на Windows).

## Контроли

```bash
bash dev/pointer_forms/coder/p2911/run_controls_all.sh mac-s5-NN
```

Корень — этот checkout (`LMX_ROOT` при необходимости). Без `lmx-dev` Graph вызывается напрямую
(`host_paths.run_under_driver` / `run_controls.py`). С собранным `lmx-dev` — sandbox-build и abi-stand.

На Mac 5 дек 2026 (`mac-s5-03`, после пакета `required` и фикса `x = nil`):

- пять стадий + selftests 20/20 + широкий набор (4 parts rc 0) + g2 fixed-point 12/12;
- лёгкие checks 100 % (scope/sources/chain/preflight/syscheck/admission/emit);
- declaration-form **223/238** (15 остаётся: `q = 0` для null, инициализаторы `[]Model`,
  квалифицированные типы, typeof/published — не host-специфика Mac, а пробелы Graph/s5);
- **abi-stand PASS** при собранном `build2/lmx_dev/native/lmx-dev`.

### Сборка `lmx-dev` на Mac

```bash
export LM_CC="$PWD/tools/darwin_cc.sh" LMX_GCC="$LM_CC" CC="$LM_CC"
# минимальный config.json с lock/runs и переменными стадии (см. tools/lmx_dev/native/README.md)
python3 -B tools/lmx_dev/native/build.py \
  --stage build/opus-lw/stage-LABEL \
  --frontend build/opus-lw/stage-LABEL/opus-LABEL-feh01/l2trans.exe \
  --backend  build/opus-lw/stage-LABEL/opus-LABEL-feh01/l1trans.exe \
  --cc "$LM_CC" --cxx c++ \
  --out build/lmx_dev/native/lmx-dev
```

Исходники `tools/lmx_dev/native/*.lm2` на Darwin избегают hex-эскейпов в литералах (`\x..`), которые
текущий FE отказывается принимать.

## Хостовые приспособления (уже в дереве)

| Файл | Зачем |
| --- | --- |
| `tools/darwin_cc.sh` | fortify off, `-Wl,-S`, `-include darwin_pthread_shim.h` |
| `tools/darwin_pthread_shim.h` | нет `pthread_condattr_setclock`; выравнивание часов ожидания |
| `dev/leaf_writer/opus/l1/host.sh` | на Darwin выставляет `LM_CC`/`LMX_GCC`/`CC` |
| `dev/acceptance/guarded_build.sh` | память через `vm_stat`, без `setsid` |
| `dev/leaf_writer/opus/l1/run_lw_parts.sh` | `free_mb` через `vm_stat` на Darwin; пол ~900 МБ |
| `dev/pointer_forms/coder/p2911/fixed_point_cmp.sh` | `EQUAL-EXCEPT-MACHO-LINK` (UUID + ad-hoc codesign) |
| `dev/pointer_forms/coder/p2911/run_controls_all.sh` | портативный корень; checks в `codex/p2911` |
| `dev/pointer_forms/codex/p2911/host_paths.py` | `LMX_ROOT` / поиск `lmx-dev` / прямой Graph |
| `dev/pointer_forms/helper/s5/.../lmx_graph_run.lm2` | interp `x = nil` / `x != nil` без чтения значения |
| `tools/lmx_dev/native/*.lm2` | литералы без `\x..` для Apple/FE на Darwin |

## Чего нет на Mac (намеренно)

- Отдельного `seed/darwin/` и обновления linux-отпечатка с Mac (`seed_refresh.sh` → только WSL/Linux).
- Совпадения байтов с linux `PRODUCTS.tsv` (другой формат объекта).
- Полных 238/238 declaration-form без дальнейших правок Graph (null=`0`, составные инициализаторы и т.п.).
- Обновления `seed/linux/base/inputs.sha256` / `tree1c` pins после движения non-HELD selfbuild — да; полный `seed_refresh.sh` C/PRODUCTS — нет (только Linux/WSL).
