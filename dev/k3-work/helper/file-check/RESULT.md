# Открывают ли файловые методы ядра путь с `/` на Windows

Сборка: `build/lm3-win/lmx.exe`, собрана 26 декабря 2026 (01:01), sha256 `271aadf17e5c20378197c93f76d4a767d24feba92c1a8ae9e1e9f9281888ce9b`. Это уже собранный раннер LMX (LM3) для Windows; я его не пересобирал. Запуск из этой папки, путь к сценарию на стандартный ввод:

    printf "%s\n" "C:/Nyasha_Planet/LMX/dev/k3-work/helper/file-check/file-check-script.lm3" | build/lm3-win/lmx.exe

Программа: `file-check-program.lm2` (17 строк). Пробный метод `FileProbe` (`file-probe.lm2`) склеен с ней в `file-check-script.lm3`. Ответ раннера: **63**, все шесть битов: все пути прошли.

| # | путь | метод ядра | получилось | код или слова |
|---|---|---|---|---|
| 1 | `C:/Nyasha_Planet/LMX/dev/k3-work/helper/file-check/a.txt` (абсолютный, `/`) | `Platform\path_out_count\read`, внутри `Platform\path_mode\open` и `Platform\file_mode\open` | да, 6 байт | бит 1 |
| 2 | `sub/a.txt` (относительный, `/`) | то же | да, 9 байт | бит 2 |
| 3 | запись `sub/b.txt` (режим `wb`) и обратное чтение | `Platform\path_mode\open`, `Platform\stream_bytes_count\write`, `Platform\stream\close`; чтение — `path_out_count\read` | да, записано 8 байт `written\n` | бит 4 |
| 4 | `C:\Nyasha_Planet\...\a.txt` (обратные слеши, для сравнения) | то же чтение | да, 6 байт | бит 8 |
| 4б | `'''C:\Nyasha_Planet\...\a.txt'''` (форма из запроса, отдельный прогон) | то же чтение | да, результат 1 | 1 |
| 5а | `C:/Nyasha_Planet/.../file-check/my file.txt` (путь с пробелом, `/`) | то же | да, 6 байт | бит 16 |
| 5б | `C:/Nyasha_Planet/.../file-check/файл.txt` (путь с русской буквой, `/`) | то же | да, 3 байта | бит 32 |
| к | контроль: `nope.txt` и неверный размер `sub/a.txt` | то же | нет, ответ 0 | проверка умеет падать |

Что проверяет метод `look` программы: байтовый размер файла и первый байт. Размер совпал с размером файла, значит файл прочитан целиком. Побайтного сравнения всего текста нет.

Почему `/` и русская буква работают: ветка `os:` для Windows у `Platform\file_mode\open` переводит путь из UTF-8 в UTF-16 (`Platform\text_wide\to_wide`) и открывает его через `c._wfopen`. Этот вызов принимает `/` как разделитель пути. Ветка по умолчанию использует `c.fopen(path mode)`.

Ограничения: проверен раннер LM3 (интерпретатор), а не скомпилированная программа; сборка от 26 декабря. Скомпилированный вариант прогоню тем же сценарием, когда появится место на Windows-инструменте.

Файлы в этой папке: `file-check-program.lm2`, `file-probe.lm2`, `file-check-script.lm3`, `control-script.lm3`, `triple-script.lm3`, `run-1.out` (ответ 63), `a.txt`, `sub/a.txt`, `my file.txt`, `файл.txt`. Файл `sub/b.txt` создаёт сама программа при запуске.
