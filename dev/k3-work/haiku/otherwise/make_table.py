# builds the otherwise table: decisions.py + the 221 table + the 222 answers + the probes (copied from WSL) -> TSV, PROBES and README in the agent folder
import csv, sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decisions as d
S = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Nyasha_Planet/LMX"
OUT = f"{ROOT}/dev/k3-work/haiku/otherwise"

def read_pairs(path):
    got = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8", errors="replace"):
            p = line.rstrip("\n").split("\t")
            if len(p) >= 3:
                got[p[0]] = (p[1], p[2])
    return got
st = read_pairs(f"{S}/answers-222-st.tsv")
op = read_pairs(f"{S}/answers-222-op.tsv")
got222 = {**st, **op}
probes = read_pairs(f"{S}/probes-st.tsv")
fixed_st = read_pairs(f"{S}/fixed-st.tsv")
fixed_op = read_pairs(f"{S}/fixed-op.tsv")
native = ""
if os.path.exists(f"{S}/native-s2148.txt"):
    native = open(f"{S}/native-s2148.txt", encoding="utf-8", errors="replace").read().strip().split("\n")[-1].split(": ")[-1].strip()
v221 = {}
with open(f"{ROOT}/dev/k3-work/mac/CHECKS-221.tsv", encoding="utf-8") as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        v221[r["program"][:-4]] = r

def pr2(dct, key):
    a = dct.get(key)
    if not a:
        return "(проба ждёт очереди)"
    return f"транслятор «{a[0][:110]}», интерпретатор «{a[1][:110]}»"

origs = read_pairs(f"{S}/origs-op.tsv")
PH = {"[ПРОБА_G0710]": pr2(probes, "g0710/plain.lm2"), "[ПРОБА_S2113]": pr2(probes, "s2113/head.lm2"),
      "[ПРОБА_S2499]": pr2(probes, "s2499/03a.lm2"), "[ПРОБА_S0896]": pr2(probes, "s0896/03b.lm2"),
      "[ПРОБА_S3020A]": pr2(fixed_st, "s3020/01a.lm2"), "[ПРОБА_S3020B]": pr2(fixed_st, "s3020/01b.lm2"),
      "[ПРОБА_O0229ORIG]": pr2(origs, "o-types0229/orig.lm2"),
      "[NATIVE_S2148]": native or "(native ждёт очереди)"}
def fill(t):
    for k, v in PH.items():
        t = t.replace(k, v)
    return t

def short(t, n=150):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[:n-1] + "…"

rows = []
for name, table, expected, kind, road, reason, executor in d.D:
    key = name + ".lm2"
    r221 = v221.get(name, {})
    a = got222.get(key)
    rows.append(dict(program=name, table=table, expected=expected, v221=r221.get("verdict_221", ""),
                     tr221=r221.get("translator", ""), in221=r221.get("interpreter", ""),
                     tr222=a[0] if a else "(ждёт очереди)", in222=a[1] if a else "(ждёт очереди)",
                     kind=kind, road=road, reason=fill(reason), executor=executor))
ready = sum(1 for r in rows if r["tr222"] != "(ждёт очереди)")
cols = ["program", "table", "expected", "v221", "tr221", "in221", "tr222", "in222", "kind", "road", "reason", "executor"]
with open(f"{OUT}/TABLE-222.tsv", "w", encoding="utf-8", newline="\n") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(cols)
    for r in rows:
        w.writerow([r[c] for c in cols])
with open(f"{OUT}/PROBES-222.tsv", "w", encoding="utf-8", newline="\n") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["program", "what", "translator", "interpreter"])
    for name, what in [("g0710/plain.lm2", "(a b c) := (1 2 3) without the wrappers; expected 14"),
                       ("s2113/head.lm2", "fields :[]@[]char alone; expected 0"),
                       ("s2499/03a.lm2", "corrected s2499/03a (out :@Original …); expected 9"),
                       ("s0896/03b.lm2", "book program unchanged; expected 5")]:
        a = probes.get(name, ("(ждёт)", "(ждёт)"))
        w.writerow([name, what, a[0], a[1]])
    w.writerow(["fixed o-types0229/01a.lm2 (books)", "@source; expected 99", fixed_op.get("o-types0229/01a.lm2", ("(ждёт)", "(ждёт)"))[0], fixed_op.get("o-types0229/01a.lm2", ("(ждёт)", "(ждёт)"))[1]])
    w.writerow(["fixed s3020/01a.lm2 (books)", "canonical; expected 11", fixed_st.get("s3020/01a.lm2", ("(ждёт)", "(ждёт)"))[0], fixed_st.get("s3020/01a.lm2", ("(ждёт)", "(ждёт)"))[1]])
    w.writerow(["fixed s3020/01b.lm2 (books)", "canonical; expected 10", fixed_st.get("s3020/01b.lm2", ("(ждёт)", "(ждёт)"))[0], fixed_st.get("s3020/01b.lm2", ("(ждёт)", "(ждёт)"))[1]])
    w.writerow(["native s2148/01b (DIRECT, all stages)", "the native value (not run before)", native or "(ждёт)", "—"])
    o = origs.get("o-types0229/orig.lm2", ("(ждёт)", "(ждёт)"))
    w.writerow(["original o-types0229/01a (no @), before the books merge", "99 expected; the no-@ call", o[0], o[1]])
    for k, what in [("s3020/01a.lm2", "fixed s3020/01a (books) — canonical; expected 11"), ("s3020/01b.lm2", "fixed s3020/01b (books) — canonical; expected 10")]:
        a = fixed_st.get(k, ("(ждёт)", "(ждёт)"))
        w.writerow([k, what, a[0], a[1]])
kinds = collections.Counter(r["kind"] for r in rows)
BIN = "cde26e2ed321e6953acc5eac562cf33a22ef5a50e3343fb44b8be3ce09e2598a"
L = []
A = L.append
A("# Иначе (45) и непрочитанные (10) книжные программы: решения на 222 (haiku)")
A("")
A("Исходная таблица: `dev/k3-work/mac/CHECKS-221.tsv` (e42325c59a). Программы: `dev/k3-work/astra-web/books/`. Ядро: `/tmp/k3-opus-t222b/lmx` на WSL, sha256 `" + BIN + "`, 1967280 байт, сборка 26 дек. 09:54; по словам Опуса это тот байт, что уйдёт на главную ветку. Один прогон за раз через `room_wsl_q.sh` (ROOM_WHO=haiku). Ответы 222 получены для **" + str(ready) + " из " + str(len(rows)) + "** строк.")
A("")
A("## Итог по видам")
A("")
A(f"- **1 — ядро неверно:** {kinds['1']} строк.")
A(f"- **2 — программа неверна:** {kinds['2']} (исправлены: три внесены Опусом в `books/`, `s2499/03a` в `fixed/` для слияния).")
A(f"- **3 — ожидание неверно:** {kinds['3']} (`s0896/03b`: значение под @ видит свой уровень целиком; ожидание 5).")
A(f"- **4 — книга открыта:** {kinds['4']} (все восемь открытых строк решены Опусом по предложениям автора).")
A(f"- **так (верно):** {kinds['так']} строк: g0596/01b и g0690/01a — устаревшие вердикты (ожидание сменили по слову автора 26 дек., ответы совпадают); остальные — верные по исходу.")
A("")
A("## Восемь открытых строк — решения Опуса (10:2x) и что я проверил")
A("")
A("- `s0056/01d`, `s0056/03b` — вид 1, mac-numbers: отказ верен, LMX_grammar :210 «Compilation reports an error when a number is required»; объявленное `:int` требует число, поле читается или нет. Заметка o05 («непрочитанное поле не проверяется») этим не принята.")
A("- `s0221/01b` — вид 1, mac-numbers: отказ верен, LMX_semantics :227 «Converting `1.5 → i32` … requires an explicit numeric-profile rule». Проверено: строка есть; мой первый поиск по «numeric profile» (без дефиса) её пропустил.")
A("- `g0710/01a` — вид 1, mac-sonnet: 14 верно: :2454 (групповое присваивание, позиционное соответствие), грамматика :1161 `(a b c) := (c a b)`, :723 снимает одиночные обёртки. Проба без обёрток тоже отказывает (см. «Пробы»): первая запись в место без значения падает, левые места считаются чтением (уточнение mac-sonnet; строку ведёт он).")
A("- `s2113/01a` — вид 1, mac-sonnet: голова `[]@[]char` — форма грамматики :913. Проба головы без пустого значения отказывает так же (missing separator, строка 4): парсер отвергает саму голову, а не только пустое значение (поправка к предположению Опуса; см. «Пробы»).")
A("- `s2499/03a` — вид 2: шаг через голый `@` не имеет модели (LMX_semantics :1920, «a single @ is a void pointer»). Программа исправлена: `out :@Original (copy(Make\\source()))`.")
A("- `s0896/03b` — вид 3: ожидание 5. Значение под `@` видит свой уровень целиком: авторская страница `html/language.en.md:17–35` (`@:` с `first := @remember`, `remember:` ниже; результат 8 и 11 в строке 39); память 26 дек. Запрет :906 относится к голым атомам.")
A("- `s2148/01b` — так, по Опусу: :2157 говорит о L3 и интерпретируемом L2 и кончается «Native L2 omits automatic checks». Интерпретатор отказывает. Native на этой сборке даёт [NATIVE_S2148] — так и должно быть (:2157, native L2 не проверяет; решено Опусом).")
A("- `g0577/04b` — так: интерпретатор отказывает при использовании; native L2 ничего не проверяет.")
A("- `s2046/02b` — так: оба отказа теми же словами.")
A("")
A("## Непрочитанные 10 — почему не были прочитаны")
A("")
A("Судья `judge.py` ставит `?` на отказ, у которого изменились слова («to be read by hand»), и `непроверяемо` на неверные программы. Вручную их никто не читал: mac-numbers разобрал три (`s2148/01b`, `s3020/01a`, `s3020/01b`). Здесь разобраны все десять: `s0896/03b`, `s1636/02b`, `s1785/01b`, `s1801/02b`, `s1941/01b`, `s2046/02b`, `s2148/01b`, `s2408/03a` (`?`), `s3020/01a`, `s3020/01b` (`непроверяемо`).")
A("")
A("## Ошибки ядра, записанные для fifth (интерпретатор и sys)")
A("")
A("- `o-types0229/01a` без `@`: интерпретатор принимает вызов и отвечает 99; транслятор отказывает. Книга types:231 требует адрес.")
A("- `s2499/03a` без модели: интерпретатор отвечает 9, хотя шаг через голый `@` не имеет модели (:1920).")
A("- `s0726/01a`, `s0726/01b`: интерпретатор отказывает `sys.priority` без потока («the arena of the Thread has no TYPE»), книга 6.3 (:730–734) даёт его без потока.")
A("- `s1646/01b`: интерпретатор принимает `D\\Inner` под const; книга 7.2.3 (:1003) велит отказать (mac).")
A("- `s3001/01a`, `s3320/02a`, `s3320/02b`, `s3387/01a`, `s3387/01b`, `s2986/01a`, `s2986/01b`: `sys.fromLmx` и `sys.toLmx` на 222 не записаны («the sys operations are not written in this slice»); за ними — статическая проверка reads (walk.lm2:24013–24023), см. `s3001/01a`.")
A("")
A("## Исправленные программы (вид 2)")
A("")
A("- `books/o-types0229/01a.lm2`, `books/s3020/01a.lm2`, `books/s3020/01b.lm2` — внесены Опусом; мои копии в `fixed/` совпадают с ними байт в байт (проверено).")
A("- `fixed/s2499/03a.lm2` — `out :@Original (copy(Make\\source()))` (строка 14). Для `books/` сливает Опус.")
A("")
A("## Пробы (отдельные программы, не из книг)")
A("")
A("Лежат в `probes/`. Проба — это не новая книжная программа: она проверяет, в чём причина строки. Результаты — `PROBES-222.tsv`.")
A("")
A("- `probes/g0710/plain.lm2`: `(a b c) := (1 2 3)` без обёрток, ожидание 14.")
A("- `probes/s2113/head.lm2`: `fields :[]@[]char` без пустого значения, ожидание 0.")
A("- `fixed/s2499/03a.lm2`: исправленная программа, ожидание 9.")
A("- `probes/s0896/03b.lm2`: книжная программа без изменений, ожидание 5 (запуск обеих сторон, а не только сборка).")
A("")
A("## Имена программ, указывающие не на то место книги")
A("")
A("- s2922 (строка 2922 — «Tables»): правило длины — semantics :2335 и :2153.")
A("- s0476 (476 — структуры): правило (i)name — :902 и :385.")
A("- s3320 (3320 — вставка): правило — :3885 и :3006; grammar :596.")
A("- s3387 (3387 — редактор): sys.toLmx — :2991.")
A("- s0056 (56 — «One program graph»): правило числа — grammar :210.")
A("- s2148 (2148 — заголовок раздела): :2153 и :2157.")
A("- g0011 (11 — заголовок): правило результата — semantics :1426 (9.1.1).")
A("- g0710 (710 — поля и вложенные формы): групповое := — :2454 и grammar :1161.")
A("- g0596 и g0690: число клеток задано словом автора 26 декабря (память «length counts every cell»), а не строкой книги. Книга :690 говорит «метки остаются в тексте строки»; слово автора уточняет, что строка с меткой — длина 2. Книгу стоит привести к слову автора.")
A("")
A("## Замечания к заметке mac-numbers `o05/README.md`")
A("")
A("1. `o-types0069`: заметка говорит «программы ждут обратного», но ожидания 0 и 1 совпадают с types:77 (sizeof(bool) = sizeof(char)) и с ответами. Строки так.")
A("2. `s2148/01b`: заметка говорит, что native даёт 19 и что :2157 это разрешает. Оставлено по Опусу (так); native проверен отдельно (см. «Пробы»).")
A("3. `s0056/01d`, `03b`: «непрочитанное поле не проверяется» не принято Опусом (вид 1, :210).")
A("")
def _n(x):
    x = re.sub(r"\s+", " ", x).strip()
    for tail in (" L1Unit prints", " every method is walked", " · Tool L1Unit"):
        x = x.split(tail)[0]
    return x[:150]
A("## Что изменилось на 222 против 221")
A("")
A("Сравнение полного текста ответов (до 150 знаков, без хвостов `L1Unit prints`); изменения текста, а не ответа, отмечены так же. Строка `o-types0229/01a` — по исправленной программе (см. выше).")
A("")
for r in rows:
    ch = []
    if _n(r["tr222"]) != _n(r["tr221"]):
        ch.append(f"транслятор: было «{_n(r['tr221'])[:80]}», стало «{_n(r['tr222'])[:80]}»")
    if _n(r["in222"]) != _n(r["in221"]):
        ch.append(f"интерпретатор: было «{_n(r['in221'])[:80]}», стало «{_n(r['in222'])[:80]}»")
    if ch:
        A(f"- `{r['program']}`: " + "; ".join(ch))
A("")
A("## Лишний файл")
A("")
A("`probes/s0896-03b-original.lm2` — дубликат `books/s0896/03b.lm2`, попал в папку по моей ошибке. Удалить не удалось (защита от удаления); по решению Опуса оставлен как есть, общему делу не мешает.")
A("")
A("## Таблица")
A("")
A("Колонки: программа · ожидание · транслятор 222 · интерпретатор 222 · вид · исполнитель · причина. Полная таблица с колонками 221 — `TABLE-222.tsv`.")
A("")
A("| программа | ожидание | транслятор 222 | интерпретатор 222 | вид | исполнитель | причина |")
A("| --- | --- | --- | --- | --- | --- | --- |")
for r in rows:
    A("| `{}` | {} | {} | {} | {} | {} | {} |".format(r["program"], short(r["expected"], 60), short(r["tr222"], 110), short(r["in222"], 110), r["kind"], r["executor"], r["reason"]))
A("")
A("Вид: 1 — ядро, 2 — программа, 3 — ожидание, так — верно. Исполнители, назначенные Опусом, без пометки «предл.»; «предл.» — моё предложение, Опус назначит.")
A("")
A("## Что дальше")
A("")
A("- Когда дописаны ответы 222 (строки в очереди и три оператор-строки) и пробы — перегенерировать таблицу и отправить на главную ветку.")
A("- Строки книги, на которые опираются решения, я прочитал по файлам (ссылки в колонке «причина» — по моим выпискам разбора; не все строки перечитаны заново).")
open(f"{OUT}/README.md", "w", encoding="utf-8", newline="\n").write("\n".join(fill(x) for x in L) + "\n")
print("rows", len(rows), "222 ready", ready, "kinds", dict(kinds), "probes", len(probes), "native", bool(native))
