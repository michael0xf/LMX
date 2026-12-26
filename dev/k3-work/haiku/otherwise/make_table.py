# builds the otherwise table: decisions.py + the 221 table + the 222 answers (copied from WSL) -> TSV and README in the agent folder
import csv, sys, os, re, collections
sys.path.insert(0, os.path.dirname(__file__))
import decisions as d
ROOT = "C:/Nyasha_Planet/LMX"
OUT = f"{ROOT}/dev/k3-work/haiku/otherwise"
S = os.path.dirname(os.path.abspath(__file__))
def read_answers(path):
    got = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8", errors="replace"):
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 3:
                got[parts[0]] = (parts[1], parts[2])
    return got
st = read_answers(f"{S}/answers-222-st.tsv")
op = read_answers(f"{S}/answers-222-op.tsv")
got222 = {**st, **op}
v221 = {}
with open(f"{ROOT}/dev/k3-work/mac/CHECKS-221.tsv", encoding="utf-8") as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        v221[r["program"][:-4]] = r
def short(t, n=150):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[:n-1] + "…"
rows = []
for name, table, expected, kind, road, reason, executor in d.D:
    key = name + ".lm2"
    r221 = v221.get(name, {})
    a = got222.get(key)
    tr222 = a[0] if a else "(ждёт очереди)"
    in222 = a[1] if a else "(ждёт очереди)"
    rows.append(dict(program=name, table=table, expected=expected, v221=r221.get("verdict_221", ""),
                     tr221=r221.get("translator", ""), in221=r221.get("interpreter", ""),
                     tr222=tr222, in222=in222, kind=kind, road=road, reason=reason, executor=executor))
ready = sum(1 for r in rows if r["tr222"] != "(ждёт очереди)")
with open(f"{OUT}/TABLE-222.tsv", "w", encoding="utf-8", newline="\n") as fh:
    cols = ["program", "table", "expected", "v221", "tr221", "in221", "tr222", "in222", "kind", "road", "reason", "executor"]
    w = csv.writer(fh, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writerow(cols)
    for r in rows:
        w.writerow([r[c] for c in cols])
kinds = collections.Counter(r["kind"] for r in rows)
lines = []
A = lines.append
A("# Иначе (45) и непрочитанные (10) книжные программы: разбор на 222 (haiku)")
A("")
A("Исходная таблица: `dev/k3-work/mac/CHECKS-221.tsv` (e42325c59a, главная ветка). Программы: `dev/k3-work/astra-web/books/` (как есть, кроме исправленных ниже). Ядро: кандидат 222 `/tmp/k3-opus-t222b/lmx` на WSL, один прогон за раз через `room_wsl_q.sh` (ROOM_WHO=haiku). Ответы 222 получены для **" + str(ready) + " из " + str(len(rows)) + "** строк; остальные отмечены «ждёт очереди» и будут дописаны.")
A("")
A("## Итог по видам")
A("")
A(f"- **1 — ядро неверно:** {kinds['1']} строк (из них несколько «не написано» — exit 15 там, где книга даёт правило).")
A(f"- **2 — программа неверна:** {kinds['2']} (исправлены в `fixed/`, см. ниже; книгу не трогаю).")
A(f"- **3 — ожидание неверно:** {kinds['3']}.")
A(f"- **4 — книга открыта:** {kinds['4']} (решает Opus или автор).")
A(f"- **так (верно):** {kinds['так']} строк: 2 вердикта устарели (g0596/01b и g0690/01a: ожидание сменили по слову автора 26 декабря, ответы совпадают), 8 строк верны по исходу (два отказа, причина совпадает или сформулирована иначе).")
A("")
A("## Почему 10 непрочитанных не были прочитаны")
A("")
A("Судья `judge.py` ставит `?` на отказ, у которого изменились слова (\"to be read by hand\"), и `непроверяемо` на неверные программы. Вручную эти строки никто не читал: mac-numbers разобрал три из них (s2148/01b, s3020/01a, s3020/01b). Здесь разобраны все десять: s0896/03b, s1636/02b, s1785/01b, s1801/02b, s1941/01b, s2046/02b, s2148/01b, s2408/03a (`?`), s3020/01a, s3020/01b (`непроверяемо`).")
A("")
A("## Исправленные программы (вид 2)")
A("")
A("- `fixed/o-types0229/01a.lm2`: строка 9 `Borrow\\setFirst(source)` → `Borrow\\setFirst(@source)` (книга types:231: «Pass the Array's address, `@source`»).")
A("- `fixed/s3020/01a.lm2` и `fixed/s3020/01b.lm2`: строка 5 `mem :@KernelArena Message\\chunk_size\\open(4096U)` заменена двумя строками, как в `books/s3020/01c` и `01d` (base через chunk_size, mem через canonical_chunk_size(base 4096U)). Проверено: `fixed/s3020/01a` = `books/s3020/01c`, `fixed/s3020/01b` = `books/s3020/01d` построчно.")
A("- Файлы в `books/` не менялись: `k3_share` берёт только свою папку. Слить в `books/` может Opus.")
A("")
A("## Ошибка интерпретатора, записана с остальными")
A("")
A("`o-types0229/01a` без `@` интерпретатор принимает и отвечает 99; транслятор отказывает (нет пути от типа фактического Array к типу входа). Книга types:231 требует адрес. Это ошибка ядра (интерпретатор), вид 1, исполнитель предлагается mac-opus.")
A("")
A("## Имена программ, которые указывают не на то место книги")
A("")
A("Строка по имени программы не всегда несёт правило. Правило найдено в другой строке; ниже — куда смотреть:")
A("")
A("- s2922 (строка 2922 — «Tables»): правило длины — semantics :2335 и :2153.")
A("- s0476 (476 — структуры): правило (i)name — :902 и :385.")
A("- s3320 (3320 — вставка): правило — :3885 и :3006, grammar :596.")
A("- s3387 (3387 — редактор): sys.toLmx — :2991.")
A("- s0056 (56 — «One program graph»): правило числа — grammar :210.")
A("- s2148 (2148 — заголовок раздела): :2153 и :2157.")
A("- g0011 (11 — заголовок): правило результата — semantics :1426 (9.1.1).")
A("- g0710 (710 — поля и вложенные формы): групповое := в книге не описано.")
A("- g0596 и g0690: число клеток задано словом автора 26 декабря (см. память «length counts every cell»), а не строкой книги. Книга :690 говорит «метки остаются в тексте строки»; слово автора уточняет: строка с меткой — длина 2. Книгу стоит привести к слову автора.")
A("")
A("## Замечания к заметке mac-numbers `o05/README.md`")
A("")
A("1. `o-types0069`: заметка говорит «программы ждут обратного», но ожидания 0 и 1 совпадают с types:77 (sizeof(bool) = sizeof(char)) и с ответами. Строки так.")
A("2. `s2148/01b`: заметка говорит, что native даёт 19 и что :2157 это разрешает. Первая фраза :2157 запрещает обёртку индекса («must not wrap»). Вид 1, native. Проверить запуском (native в отрицательном ожидании не запускается).")
A("3. `s0056/01d`, `03b`: «непрочитанное поле не проверяется» — их чтение; книга (grammar :210 «when a number is required») этого не решает: вид 4.")
A("")
A("## Таблица")
A("")
A("Колонки: программа · ожидание · транслятор 222 · интерпретатор 222 · вид · исполнитель · причина. Полная версия с колонками 221 — `TABLE-222.tsv`.")
A("")
A("| программа | ожидание | транслятор 222 | интерпретатор 222 | вид | исполнитель | причина |")
A("| --- | --- | --- | --- | --- | --- | --- |")
for r in rows:
    A("| `{}` | {} | {} | {} | {} | {} | {} |".format(r["program"], short(r["expected"], 60), short(r["tr222"], 110), short(r["in222"], 110), r["kind"], r["executor"], r["reason"]))
A("")
A("Исполнители: назначенные Опусом — пункты 2, 3, 4, 5, 6, 7, 8 моей первой буквы; «предл.» — моё предложение, Опус назначит. Вид 4 решает Опус.")
A("")
A("## Что дальше")
A("")
A("- Когда 222 будет на главной ветке (около 10:50), строки видов 1 и 4, найденные на 221, повторно спрашиваются у этого ядра (Опус назвал срок).")
A("- Исправленные программы (вид 2) проверяются прогоном, после которого их примут в `books/`.")
A("- Native для `s2148/01b`: отдельный запуск, чтобы подтвердить 19.")
open(f"{OUT}/README.md", "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("rows", len(rows), "with 222 answers", ready, "kinds", dict(kinds))
