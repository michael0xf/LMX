from pathlib import Path as P
def get(f):return P(f).read_text(encoding='utf8')
def put(f,s):P(f).write_bytes(s.encode())
p='docs/TENSOR_IMPLEMENTATION_PLAN.md';s=get(p).replace('текущий вывод infix spelling в `l2_graph_tool.lm2:889`','печать infix spelling в `lm_graph_emit_tree` (`selfbuild/src/l2src/l2_graph_tool.lm2:890` текущего дерева; строка 889 проверяет делитель)')
s=s.replace('Для них нужно явно выбрать runner и manifest.', 'Для каждого входа зарегистрировать разбор со spans/diagnostic в штатном `parser-suite`, а режимы исполнения и ожидаемую фазу отказа проводить через существующий `graph-check` в `selfbuild/tools/lmxtool_methods.lm2`. Указать реально использованный список; отдельно сохранить результаты каждой из 40 строк и отсутствующие покрытия.')
s=s.replace('## 8. Этап 5: индексные связи и reducer', '## 8. Этап 5: индексные связи и reducer\n\nЗдесь требуется реализация поверх общего access и проверенных осей. Расписку модели reducer использовать как ожидаемые значения и форму для производственного теста.')
s=s.replace('## 9. Этап 6: минимальный fuse','## 9. Этап 6: минимальный fuse\n\nЭта стадия опирается на общий план Map и карты доступов writer из этапов 3–4. Наличие декларации метода в каталоге не устанавливает его машинный вход.')
put(p,s)
p='next_core_tasks_v3.md';s=get(p).replace('`@(N)T`, самостоятельный `@T`, смешанные оси','`@(N)T`, `[](sizes)T` с одним чтением массива точных размеров и скалярным контролем ранга, самостоятельный `@T`, смешанные оси');put(p,s)
p='LMX_blog/2026-11-27-expression-notation.md';assert not P(p).exists()
put(p,"""# Префиксная и инфиксная запись Expression

О режиме `prefix` автор написал 27 ноября 2026 года:

> prefix (переводит разбор на строго префиксный режим и отменяет все приоритеты)

О месте переключения в выражении:

> сам prefix соответственно имеет высший приоритет в выражении, разумеется после скобок

Скобки задают границу вложенного выражения. В этой области выбор режима предшествует груп­пировке обычных операций. `infix` включает обычные приоритеты, `prefix` разбирает строгую префиксную запись. [Грамматика](../docs/spec/LMX_grammar.ru.md#expression-notation) · [Примеры деревьев](../docs/spec/EXPRESSION_ALGORITHM.md#expression-notation).

В том же пакете опубликовано отдельное авторское уточнение о квадратном подпарсере. Оно воспроизведено в [рабочем договоре подпарсера](../docs/spec/BRACKET_SUBPARSER.ru.md). Подпарсер вызывает основной разбор для вложенного выражения и `{…}`. Основной возвращает разобранное вхождение и позицию продолжения.
""".replace('груп­пировке','группировке'))
p='steps/docs-edits-log.md';s=get(p).replace('Операторы `prefix` и `infix` выбирают режим группировки внутри области выражения.', 'Операторы `prefix` и `infix` выбирают режим группировки внутри области выражения. [Слова автора](../LMX_blog/2026-11-27-expression-notation.md).');put(p,s)
p='build2/astra-tensor-20261127/stage_own.py';s=get(p).replace("'README.md READ.ME to_fable","'LMX_blog/2026-11-27-expression-notation.md README.md READ.ME to_fable");put(p,s)
