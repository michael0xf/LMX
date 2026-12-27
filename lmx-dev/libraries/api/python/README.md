# LMX из Python

Пакет `lmx` вызывает [C API версии 1](../../../../html/c-api/lmx.h) через стандартный модуль `ctypes`. Чтение, изменение и запись данных выполняет библиотека LMX в памяти процесса Python. Для пакета достаточно Python 3.9 или новее с `ctypes`. У отдельного примера прямых вызовов `example.py` в [комплекте Embedded](../../install/compact/SDK.md) требование Python 3.11 или новее.

Через `c.message(source)` программа может отправить одно сообщение LMX и сразу получить ответ в виде документа. Например, запрос `tools/list` возвращает список действий, которые предлагает приложение. Передайте текст сообщения как `str` или байты UTF-8 как `bytes`.

```python
import lmx

request = '''message:
    id: "list-1"
    expression:
        invoke:
            method: "tools/list"
'''
with lmx.Context() as c:
    with c.message(request) as reply, reply["message"] as packet:
        print(packet["correlation"])
        print(reply.dumps())
```

Поле `correlation` содержит идентификатор запроса, здесь `list-1`. В поле `expression` получатель возвращает результат (`result`) или причину отказа (`failure`). Ошибка разбора самого сообщения вызывает `lmx.ParseError`. Если в библиотеке ещё нет `lmx_message`, метод `c.message` выдаёт `lmx.ModuleError` с кодом `lmx.Status.UNAVAILABLE`. Остальные методы остаются доступны.

## Установка

Распакуйте LMX-Embedded с ABI 1 для своей системы и архитектуры Python. Сохраните каталог `lmx` рядом с библиотекой и оставьте лицензии в комплекте. Сборка расширения, установка через `pip` и доступ к сети не требуются.

| Система | Файл в корне комплекта |
| --- | --- |
| Linux | `liblmx.so` |
| macOS | `liblmx.dylib` |
| Windows | `lmx.dll` |

Поместите файл `counter.py` в корень комплекта. Запустите `python3 counter.py` или `py -3 counter.py` в Windows.

```python
import lmx

with lmx.Context() as c:
    with c.read("count: 0\n") as doc:
        doc["count"] += 1
        print(doc.dumps())
```

Результат — `count: 1`. Для запуска своего приложения из другого каталога добавьте корень распакованного комплекта в путь поиска модулей Python. Например, в Linux и macOS можно задать путь для одного запуска.

```sh
PYTHONPATH="$HOME/LMX-Embedded" python3 counter.py
```

В PowerShell можно задать путь для текущего сеанса.

```powershell
$env:PYTHONPATH = Join-Path $HOME "LMX-Embedded"
py -3 .\counter.py
```

По умолчанию `Context()` ищет библиотеку на уровень выше каталога пакета. Если библиотека лежит отдельно, передайте абсолютный путь, например `lmx.Context("/opt/lmx/liblmx.so")`. Отсутствие файла вызывает `FileNotFoundError`, другая архитектура — `lmx.ArchitectureError`, несовместимая версия ABI или отсутствие обязательной функции — `lmx.ABIError`.

## Чтение и владение

- Обращайтесь к одному контексту по очереди. Следующий вызов может сделать другой поток. Блок `with` освобождает оставшиеся значения в обратном порядке и закрывает контекст. Явный `c.close()` при живых значениях вызывает `lmx.BusyError`. Освободите их через `close()` и повторите вызов.
- `c.read(source)` принимает `str` или `bytes`. У `doc.dumps()` результат имеет тип `str`, у `doc.dump_bytes()` — `bytes`. `value.view()` копирует ровно выданное библиотекой число байтов, включая внутренние нули.
- `doc[name]` копирует одиночный скаляр в Python. Составное значение возвращается как `Value`. Для доступа к исходной структуре используйте `with doc.field(name) as field`. После изменения заново получите дочерние поля. Устаревшее представление вызывает `lmx.StaleError`.
- `doc.nth(name, 1)` возвращает дескриптор второго вхождения. `doc.items()` сохраняет порядок и повторы. Для повторяющихся имён укажите `doc.to_dict(duplicates="first")` или `doc.to_dict(duplicates="last")`, иначе преобразование вызовет `lmx.AmbiguousError`.
- `None` соответствует `LMX_NULL`. Отсутствующий ключ вызывает `KeyError`. В исключениях `lmx.LMXError` доступны числовой код `code`, путь `path` и снимок диагностики `diagnostic`.

## Именованные операции

`c.do(name, input, options)` передаёт операцию ядру. Для пропущенного аргумента используйте `None`, для явного пустого значения передайте дескриптор `c.value(None)`. Доступные операции зависят от версии библиотеки и подключённых модулей. Например, для [таблицы из руководства](../../../../html/c-api.ru.md#tables) поиск и сумму можно получить так.

```python
with c.read(source) as doc, doc.field("table") as field:
    with c.table(field) as table:
        print(table.find(2))
        print(table.sum("tons"))
        rows = table.where("tons", "ge", 10.0)
        with table.select(rows=rows) as selected:
            print(selected.sum("tons"))
```

## Проверка из корня репозитория

Укажите абсолютный путь к той же библиотеке, на которой проверяете клиент C. Для проверки только работы с документами добавьте к команде `-p test_lmx.py`. Общий прогон также проверяет таблицу до и после записи и повторного чтения.

```sh
P=lmx-dev/libraries/api/python
PYTHONPATH="$P" LMX_TEST_LIBRARY="$HOME/LMX-Embedded/liblmx.so" \
    python3 -B -m unittest discover -s "$P/tests" -v
```
