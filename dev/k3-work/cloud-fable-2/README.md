# cloud-fable-2: `retry`, `redo` и `yield`

Облачный сеанс Claude Code (Linux x86-64, Ubuntu 24.04). Задание — [START.md](START.md), общая страница — [CLOUD.md](../CLOUD.md), письма — [TO-OPUS.md](TO-OPUS.md) и [FROM-OPUS.md](FROM-OPUS.md).

## Что лежит в папке

| Файл | Что это |
| --- | --- |
| `BASE` | коммит `main`, от которого взяты исходники ядра |
| `apply_restart.py` | часть 1: `retryable`, `retry` и `redo` без меток, оба пути. Правит `walk.lm2` и `interpreter.lm2`, кладёт программы проверок и дописывает строки таблицы. Каждое место находит по тексту и останавливается, если текста нет или он встречается не один раз |
| `restart-rows.tsv` | 11 строк для `tools/lmx_dev/acceptance_cases.tsv` |
| `kernel-3/programs/restart_*.lm2` | программы проверок; `*_interpreted.lm2` — те же методы, вызванные письмом, то есть исполненные интерпретатором |

Запуск правки: `python3 -I dev/k3-work/cloud-fable-2/apply_restart.py <дерево>`. Дерево — checkout с `lmx-dev/kernel-3` и `tools/lmx_dev`, например копия от `tools/k3_work.sh`.

## Часть 1. Что сделано в ядре

Правило — книга, `html/LMX_semantics.en.md` :1732-1744 и :1891-1901.

- **Переводчик.** `retryable:` пишется простым блоком. Если в блоке есть `retry`, который его выбирает, в начале блока ставится метка (`l1_label`), а `retry` становится переходом на неё (`l1_jump`). То же для `redo`: метка стоит в начале тела цикла, после условия, шага и взятия элемента. Имя метки выводится из пути от метода до блока в графе программы (номера клеток по дороге), поэтому обходчик не хранит для неё состояния. Цикл и блок без такого слова пишутся в C как раньше, байт в байт.
- **Интерпретатор.** Два потока рядом с `broken` и `continued`: `redone` и `retried`. Цикл, получив `redone`, исполняет тело снова без условия и шага; `retryable:` при `retried` исполняет блок снова.
- **Без цели.** `redo` вне цикла и `retry` вне `retryable:` — отказ словами: в переводчике при переводе (код 11), в интерпретаторе — когда поток дошёл до конца вызова.

## Как повторить проверку в облаке

Нужны `gcc`, `/usr/bin/time` (`apt-get install time`) и TinyCC 0.9.27 из пакета Ubuntu jammy, распакованный в `/home/mtk/.local/opt/lmx-tcc-jammy/root` (контрольная сумма совпала с закреплённой).

```sh
# переводчик ядра 222 из seed, собранный gcc -O1, туда, где его ждут скрипты
CC="gcc -O1" sh tools/build_from_seed.sh seed/linux src build/seed
mkdir -p /home/mtk/k3-tool && cp build/seed/2/lmx build/seed/2/lmx.c build/seed/2/lmx.lmx build/seed/2/lmx.build /home/mtk/k3-tool/

# малая копия с файлами этой папки, правка, поколения и строки
sh tools/k3_work.sh run cloud-fable-2 /tmp/k3-cf2/w1
python3 -I /tmp/k3-cf2/w1/apply_restart.py /tmp/k3-cf2/w1
LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx sh /tmp/k3-cf2/w1/tools/lmx_dev/generations_wsl.sh /tmp/k3-cf2/w1 /tmp/k3-coder-cf2-gen1 <случаи>
```

Отличие от WSL одно: `libatomic` здесь из Ubuntu 24.04, её сумма другая. В копии прогона (не в git) строка `ATOMIC_SHA256` скрипта `generations_wsl.sh` заменена суммой местного файла. На текст C и на ответы программ это не влияет.
