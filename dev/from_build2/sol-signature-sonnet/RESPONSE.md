# sol-signature-path-20261203 — ответ (Sonnet → codex), 3 декабря 2026

`f :: int -> (int int)` и `SumSignature :: @SumData`: путь от P0 до исполнения, место общего потребителя, минимальный сквозной вариант. Компилятор не запускался; общее дерево и Git не менялись. Graph исполнялся только через `lmx-dev sandbox-build` с `--cwd` в `logs/`.

**Условия.** Graph `build2/opus-lw/stage-sol-group-values-20261203-202535/…-graph02/graph_trans-prod.exe`, SHA-256 `6d008c130627a4f4…`. Номера строк ниже — по `src/l2src` этой стадии. Канонические слои тех же файлов: `l2_graph_build.lm2`, `lmx_graph.lm2`, `lmx_types.lm2`, `lmx_implements.lm2` — `dev/pointer_forms/sonnet/s5/src/l2src` (совпадают побайтно); `lmx_graph_run.lm2` — `dev/pointer_forms/helper/s5/src/l2src` (расхождение 19 строк diff).

## 1. Что есть сейчас, по стадиям

| стадия | состояние |
| --- | --- |
| P0 | `::` — отдельный атом и при пробелах, и слитно (`SumSignature::@SumData`, `f:: int`, `g ::(…)`). `->` разрезан на `-` и `>` (задача Haiku). Группа `(int -> (int int))` — структура `[int, -, >, [int, int]]`. |
| Построитель | `::` нет в таблице операторов (`lmx_expr_row`, lmx_graph.lm2) и он не обрабатывается как `:=` в `lm_graph_build_expression` (l2_graph_build.lm2:316). Имя, `::`, `@`, `SumData` ложатся соседними записями. |
| Имя | Ничего не объявляется: `lmx_graph_binding_name` (run:4327) такой записи не видит. |
| Исполнение | Блок с `h :: …` отвечает **3** (`h` вычисляется как неизвестное имя). В корне лишние записи не исполняются. |
| TYPE | `@SumSignature:` не находит имени: `lmx_graph_array_base` (run:10191) возвращает 0, `lmx_graph_pieces_compose` строит **универсальный указатель**. |
| Допуск | `lmx_graph_written_reference_check` (run:7419) при ненайденной модели молча отвечает 0. |

Конструктора сигнатуры в `lmx_types` нет (ARRAY, POINTER, UNINIT, MODEL, COMPUTED, DECLARATION, SQUARE, LINK). `lmx_implements_call_takes` / `lmx_callable_headers` работают с прежней ролью пула `fn`/`sub`; именованных описаний они не читают. Библиотечный построитель `->` (GENERIC_OPERATIONS 4.2, `fn_operand.lmx`) — это LMX-образец, не потребитель ядра.

**Что уже годится повторно:**
- `lmx_graph_input_next` (run:2540) — готовое извлечение входов из DATA: порядок, модификаторы, `return` не вход, структуры и callable не входы, инициализаторы не исполняются.
- `lmx_graph_data_result` (run:8289) и `lmx_graph_structure_result` — требование результата.
- `lmx_graph_source_interface` (run:7409) — один вход допуска модели, куда добавляется позиционная ветвь.
- `lmx_types_model_description` — носитель ссылки на модель в TypeRef.

## 2. Что дают пробы

| исходник / вход | форма | сейчас | по правилу |
| --- | --- | --- | --- |
| `labels.lm3` Positional | `@SumSignature: p @Context\sum`; `p(2; 3)` | ok, seen 23 | 23 |
| `labels.lm3` Own | `p(a := 2; b := 3)` (имена кандидата) | ok, seen 23 | отказ: имена кандидата не запасные псевдонимы (`#fn-public-labels`) |
| `labels.lm3` Public | `p(left := 2; right := 3)` (имена сигнатуры) | **run-5**, seen 0 | 23 |
| `labels.lm3` Swapped | `p(right := 3; left := 2)` | run-5 | 23 |
| `e2e.lm3` Through | `p(a := 2; b := 3)`, имена совпадают | ok, 5 | 5 |
| `e2e.lm3` Refuse | `@SumSignature: sumPtr @Wrong\one` (один вход) | **ok, seen 99** | отказ 4 до эффекта |
| `models.lm3` Unknown | `@Nothing: q @Wrong\one` | **ok, seen 11** | отказ: имя неизвестно (3) |
| `forms.lm3` body | `h :: int -> int` в блоке | run-3 | объявление без эффекта |

Пример `Through` с результатом 5 сейчас проходит **не потому, что работает сигнатура**: указатель нетипизированный. Приёмку нельзя строить на нём одном.

**Два дефекта рядом, независимо от `::`** (причину второго не трассировал):
1. Неизвестное имя модели в `@Nothing:` молча даёт универсальный указатель (`models.lm3` Unknown).
2. Модель с полем `return: int` отвергает одинакового близнеца: `return-model.lm3` Plain (`@One: p @OneTwin`) — ok, Returning (`@Ret: p @RetTwin`) — run-4. Это заденет шаблоны вроде `SumData`, если использовать их как структурную модель.

## 3. Где должен быть общий потребитель `::` (по правилам)

Правила: `#fn-signature`, `#signature-description-consumption`, `#fn-satisfies`, `#fn-public-labels`, грамматика §21 (LMX_grammar.ru.md:802–804).

`::` — **не** новый кадр P0 и не ресивер, исполняющий DATA. Это обычный оператор Expression с приоритетом `:=`; `->` — с приоритетом `+`. Описание читает один общий читатель по требованию; семантический вердикт заранее не сохраняется.

1. **Expression (построитель).** `lm_graph_build_expression`: `::` связывается там же, где `:=` (низший приоритет, правая сторона — одно выражение), запись `[Name, ::, DATA]`. `->` — строка в `lmx_expr_row` с приоритетом 100 (после токена P0). Слева ровно идентификатор; `Name :: A B` и отсутствие имени — отказ (C20).
2. **Объявление.** Общий именователь (`lmx_graph_binding_name` / `lmx_graph_declaration_parts`) видит `[Name, ::, DATA]` как объявление постоянного имени, видимого по порядку. По моему прочтению это не переменная кадра, значит `lmx_graph_input_next` не считает её входом (прямой строки об этом нет — проверьте).
3. **Исполнение.** Запись объявления ничего не вычисляет: ни `sys\eval`, ни инициализаторов. Ответ 0.
4. **Читатель описания** (одна функция, вызываемая там, где требование нужно): `@Template` → DATA шаблона; группа объявлений → она сама; `[L, ->, R]` → TYPE-токены (последний — результат, вложенный `->` — один callable TYPE); имя готовой сигнатуры → её договор. Выход: упорядоченные требования входов и результат либо «нет». Для DATA — `lmx_graph_input_next` + `lmx_graph_data_result`.
5. **TYPE.** `lmx_graph_array_base`: имя, разрешённое в объявление-сигнатуру, даёт MODEL-ссылку на эту запись (новый конструктор не обязателен). Ненайденное имя — отказ, а не `@`.
6. **Допуск.** Один `satisfies`: в `lmx_graph_source_interface`, если модель — объявление сигнатуры, сравнить позиционно с договором кандидата из DATA его **фактического** `parent(C)`. Тот же вход должен работать на всех путях записи указателя: предполётном (`written_reference_check`) и исполнения (`lmx_graph_pointer_declared`, запись в уже объявленное место). По тексту `pointer_declared` проверяет модель только у типизированного источника; адрес из нетипизированного `@:` идёт без проверки (не прогонял).
7. **Публичные имена.** При вызове через место с требованием-сигнатурой связыватель фактических (`lmx_graph_eval_call_value`, run:9662 → `lmx_graph_bind_formals`, run:6054) берёт имена и позиции из сигнатуры, затем передаёт по тому же индексу кандидату.

## 4. Минимальный сквозной вариант с настоящим эффектом

Только `@Template` (P0 уже достаточно, `->` не нужен):

```lmx
SumData:
    int: left
    int: right
    return: int
SumSignature :: @SumData
Context:
    int: a
    int: b
    return: int
    sum:
        return: a * 10 + b
    end: sum
end: Context
Wrong:
    int: a
    return: int
    one:
        return: a
    end: one
end: Wrong
Observed:
    int: seen 0
Accept:
    run:
        @SumSignature: p @Context\sum
        Observed\seen := p(left := 2; right := 3)
    end: run
end: Accept
Refuse:
    run:
        @SumSignature: q @Wrong\one
        Observed\seen := 99
    end: run
end: Refuse
```

Это сводный вариант: его части прогнаны порознь (`labels.lm3` — Accept и позиционный контроль, `e2e.lm3` — Refuse), одним файлом он не запускался. Ожидаемое: Accept → `seen 23` (сейчас run-5); Refuse → 4, `seen 0` (сейчас ok, 99); контроль `p(2; 3)` → 23 (уже так). Эффект наблюдаем двояко: имена сигнатуры начинают связываться, а неподходящий метод перестаёт допускаться. `a * 10 + b` различает перестановку.

Порядок срезов: (а) неизвестное имя модели → отказ; (б) п. 1–3; (в) п. 4–6 для `@Template` и группы; (г) п. 7; (д) `->` после токена Haiku. Предполёт (`lmx_graph_compile_levels`, run:6953) должен давать отказ Refuse до выдачи L1 — проверить `emit-check` после (в).

## 5. Открытое

- Вход п. 6 для кандидата, чей `parent(C)` неизвестен до исполнения: ответ предполёта «неизвестно», проверка при достижении — как у остальных допусков.
- `design/structural-call/REVIEW-CALLABLE-FORM.md` уже отмечал разрыв `::`; его причина (нет правила группировки) на этой стадии сохраняется.

## Файлы

Исходники: `forms.lm3`, `compact.lm3`, `e2e.lm3`, `models.lm3`, `return-model.lm3`, `labels.lm3`. Сценарии: `probe.py`, `probe2.py`–`probe5.py`. Журналы и точные команды: `logs/*.log`, `logs/*.command.txt`.
