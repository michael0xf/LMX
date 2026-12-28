# SYS-SIGNATURES-20261228 (finder, для coder; только перечень)

Файл: lmx-dev/kernel-3/kernel/sys.lm2 (278 строк), всё под `immutable:` → `sys:`. TSV: SYS-SIGNATURES-20261228.tsv (41 строка).

Правило, по которому читаны входы и тип результата (как написано в самом файле, sys.lm2:1–4): «Their formals are the DATA of the group, as the formals of every method are: the arena first, then the operand». То есть входы метода — формалы группы, в которой метод объявлен (строки вида `имя :TYPE` с отступом на 4 позиции глубже группы), тип результата — `return:` той же группы. Формалы уровня `sys:` (sys.lm2:167–168: `arena :@KernelArena`, `operand :@KernelLmx`, `return: @KernelLmx`) относятся ко всем методам прямо под `sys` (fromLmx, toLmx, thread, endturn, translate, compile).

Что указано «нет»: в группе нет строки `return:` (тип результата не объявлен, тело может возвращать значение). Входа `-`: группа без формалов.

Перечень (путь | входы | тип результата | строка метода):
- `sys\door\answered` | - | int | 14
- `sys\platform\buffer_size\binary` | buffer :@char, size :size_t | @char | 21
- `sys\platform\directory\close` | directory :@ | нет | 25
- `sys\platform\directory_to_ref_char\next_name` | directory :@ | @char | 30
- `sys\platform\utf16\to_utf8` | wide :@char, start :size_t | @char | 36
- `sys\platform\wide_put\put` | buffer :@char, at :size_t, unit :int | нет | 42
- `sys\platform\wide_words\split` | wide :@char | @@char | 47
- `sys\platform\wide_words\block` | wide :@char | @@char | 49
- `sys\platform\env_text\lookup` | table :@@char, name :@char | @char | 55
- `sys\platform\name\environment` | name :@char | @char | 60
- `sys\platform\path\open_directory` | path :@char | @ | 65
- `sys\platform\path_to_int\make_folder` | path :@char | int | 70
- `sys\platform\path_to_int\remove_folder` | path :@char | int | 72
- `sys\platform\path_to_int\remove_file` | path :@char | int | 74
- `sys\platform\path_to_int\kind_of` | path :@char | int | 76
- `sys\platform\path_link\make` | path :@char, target :@char, folder :int | int | 83
- `sys\platform\path_to_char\full_path` | path :@char | @char | 88
- `sys\platform\path_mode\open` | path :@char, mode :@char | @ | 94
- `sys\platform\stream_bytes_count\write` | stream :@, bytes :@, count :size_t | size_t | 101
- `sys\platform\stream_status\close` | stream :@ | int | 106
- `sys\platform\path_out_count\read` | path :@char, out_count :@size_t | @char | 112
- `sys\platform\text\line` | text :@char | нет | 116
- `sys\platform\text_code\line` | text :@char, code :int | нет | 121
- `sys\platform\text_count\line` | text :@char, count :size_t | нет | 126
- `sys\platform\uint64_t\read` | - | uint64_t | 130
- `sys\memory\address\free` | address :@ | нет | 135
- `sys\memory\count_size\allocate` | count :size_t, size :size_t | @ | 141
- `sys\memory\destination_source_count\copy` | destination :@, source :@, count :size_t | нет | 147
- `sys\memory\flag_value\store` | flag :@int, value :int | нет | 152
- `sys\memory\left_right_count\compare` | left :@, right :@, count :size_t | int | 159
- `sys\memory\text\measure` | text :@char | size_t | 164
- `sys\fromLmx` | arena :@KernelArena, operand :@KernelLmx | @KernelLmx | 174
- `sys\toLmx` | arena :@KernelArena, operand :@KernelLmx | @KernelLmx | 184
- `sys\thread` | arena :@KernelArena, operand :@KernelLmx | @KernelLmx | 194
- `sys\endturn` | arena :@KernelArena, operand :@KernelLmx | @KernelLmx | 198
- `sys\translate` | arena :@KernelArena, operand :@KernelLmx | @KernelLmx | 205
- `sys\compile` | arena :@KernelArena, operand :@KernelLmx | @KernelLmx | 211
- `sys\priority\priority` | arena :@KernelArena, operand :[]char | int | 224
- `sys\capacity\capacity` | arena :@KernelArena, operand :@KernelLmx | size_t | 251
- `sys\resize\resize` | arena :@KernelArena, operand :@KernelLmx, count :size_t | int | 263
- `sys\reserve\reserve` | arena :@KernelArena, operand :@KernelLmx, count :size_t | int | 274

Не сделано: `math.` (во вторую очередь, не начато). Разбор — грубый разборщик по отступам, проверен на выборке (строки 14–274), не на каждой строке; `sys\platform\...` с именами `uint64_t` и `directory` взяты как написано.
