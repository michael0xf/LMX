"""Review point 348(3): the wording of the phase in the docs patch script, the service docstring and the config fragment
-- the common semantic analysis before the backend's COUNT and emission; plus the two guard facts and the phase of
diagnostics. Written as a file: a shell heredoc halves backslashes.
"""
import io
import json

T = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
PKG = ("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
       "w-lmx-dev-static-coder/")


def edit(path, pairs):
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit("%s: found %d times: %r" % (path.rsplit("/", 1)[-1], text.count(old), old[:80]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("edited", path.rsplit("/", 1)[-1], len(pairs))


edit(T + "patch_static_docs.py", [
    ('''  исходника в контексте программы: разбор P0 и CHECK принятого FE (имена, типы,
  вызовы, providers). Без L1, без C, без исполнения.''',
     '''  исходника в контексте программы: разбор P0 и общий семантический анализ FE
  до backend COUNT и выдачи (имена, типы, вызовы, providers). Backend COUNT и
  выдача не выполняются: без L1, без C, без исполнения.'''),
    ('''принимает слово `--check-only` (последнее слово опций, сразу перед источником) и
проходит ту же подготовку и те же проверки, что и перевод, до первого записанного
байта: разбор P0, `lm_compiler_check_body`, проверку имён, providers и библиотеки,
правила machine-модуля — той же процедурой, которой начинается его выдача. L1,
заголовок и временный файл не создаются, C не компилируется, ничего не исполняется.
''', '''принимает слово `--check-only` (последнее слово опций, сразу перед источником) и
проходит общий семантический анализ, которым начинается перевод: разбор P0,
`lm_compiler_check_body`, проверку имён, providers и библиотеки, правила
machine-модуля — той же процедурой, которой начинается выдача модуля. Backend COUNT
и выдача не выполняются: L1, заголовок и временный файл не создаются, C не
компилируется, ничего не исполняется.
'''),
    ('''здесь проверяется как код программы; фаза выдачи L1; C-компилятор; исполнение.
''', '''здесь проверяется как код программы; backend COUNT и выдача L1; C-компилятор;
исполнение.
'''),
    ('''    "description": "Hosted L2 semantic CHECK of one .lm2 source in program context; not the ''',
     '''    "description": "The common semantic analysis of one .lm2 source in program context, before the backend's COUNT and emission; not the '''),
    ('''на проверяемом файле диагностические строки (или отказ P0). Другой код, строка о
другом файле,''', '''на проверяемом файле диагностические строки (или отказ P0); в ответе такие строки
несут `phase: static`, строки P0 — `syntax`. Другой код, строка о другом файле,'''),
    ('''перечисляются деревья, где мог бы появиться файл (`{run}`, `stage/src`, каталог
источника); список появившегося или изменившегося лежит в `writtenFiles`.
''', '''перечисляются деревья, где мог бы появиться файл (`{run}` и `stage/src` —
рекурсивно, каталог источника — один); один путь двумя написаниями — одно дерево.
Файл, который процесс добавил, изменил или удалил там, виден в `writtenFiles`.
'''),
    ('''оставленный в трёх местах; выход 0 с неготовым логом;''',
     '''оставленный в трёх местах, удалённый файл и источник внутри стадии (её глубокая
охрана); выход 0 с неготовым логом;'''),
])

edit(T + "patch_static_service.py", [
    ('''        static: the hosted L2 semantic CHECK of one .lm2 source in program context: no L1, no C, nothing executed;
''', '''        static: the common semantic analysis of one .lm2 source in program context, before the backend's COUNT and
        emission: no L1, no C, nothing executed;
'''),
])

fragment = PKG + "config-fragment.json"
data = json.loads(io.open(fragment, "r", encoding="utf-8").read())
data["operations"]["check:static"]["description"] = (
    "The common semantic analysis of one .lm2 source in program context, before the backend's COUNT and emission: "
    "no L1, no C, nothing executed. Not the normative sys\\check; no library or machine context.")
io.open(fragment, "w", encoding="utf-8", newline="").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print("config-fragment.json description updated")
