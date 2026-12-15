from pathlib import Path as P
import sys,json,re,shutil
sys.path.insert(0,'tools');import build_docs,build_semantics
def get(f):return P(f).read_text(encoding='utf8')
def put(f,s):P(f).write_bytes(s.encode())
notation={
'ru':"""Операторы `prefix` и `infix` выбирают запись в следующей области Expression. Скобки сначала задают границы вложенных областей. Внутри своей области оператор режима связывается раньше любой обычной операции, включая `**`. Переключение действует до конца этой области; если отдельные скобки не написаны, границу даёт окружающий разбор выражения. После выхода восстанавливается внешний режим.

В `prefix` операция стоит перед её аргументами. Строгий префиксный разбор не сравнивает приоритеты; вложенность задают группы и однозначные границы применения. В `infix` действует обычный группировщик LMX с приоритетами, ассоциативностью и обычными префиксными применениями. Обе записи используют тот же граф, выбор операнда и договор `left/depth/right`. Режим не создаёт левый аргумент и не меняет формалы метода. Неоднозначная роль или граница требует отказа при трансляции либо при подготовке интерпретируемого выражения до эффектов.""",
'en':"""The `prefix` and `infix` operators select a notation for the following Expression region. Parentheses first delimit nested regions. Inside its region a notation operator binds before every ordinary operation, including `**`. The selection lasts to the end of that region. With no separate parentheses the enclosing expression parser supplies the boundary. Leaving the region restores the outer mode.

In `prefix` the operation precedes its arguments. Strict prefix parsing makes no priority comparisons. Groups and uniquely determined application boundaries supply nesting. In `infix` the ordinary LMX grouper applies its precedence, associativity and ordinary prefix applications. Both notations use the same graph, operand selection and `left/depth/right` contract. The mode neither supplies a left argument nor changes the method's formals. An ambiguous role or boundary is refused at translation or during interpreted preparation before effects."""}
example={'ru':"""Например, `prefix (op a (sub b c))` передаёт `op` два правых вхождения, `a` и результат группы `sub`; `left` отсутствует. В `prefix (op a (infix (b + c * d)))` умножение связывается раньше сложения только внутри области `infix`. В обычном `a ** b ** c` сохраняется правая группировка. Проверка правила требует сравнения деревьев до исполнения пользовательских операций.""",'en':"""For example, `prefix (op a (sub b c))` passes two right occurrences to `op`, `a` and the result of the `sub` group, with `left` absent. In `prefix (op a (infix (b + c * d)))` multiplication binds before addition inside the `infix` region. Ordinary `a ** b ** c` keeps its right grouping. Test this rule by comparing trees before user operations execute."""}
gr=P('provenance/grammar.json');d=json.loads(gr.read_bytes()); sec=next(s for s in d['sections'] if s['id']=='operators')
for l in ('en','ru'):
 title={'en':'Expression notation','ru':'Нотация Expression'}[l]
 sec[l]['text']=sec[l]['text'].rstrip()+'\n\n<a id="expression-notation"></a>\n### '+title+'\n\n'+notation[l]+'\n\n'+example[l]
eb=next(s for s in d['sections'] if s['id']=='ebnf')['examples'][0]
# The derived EBNF accompanies the source-preserved examples. Use the existing Expression production.
txt=eb['text']; lines=txt.splitlines()
for i,line in enumerate(lines):
 if re.match(r'\s*expression\s+::=',line):
  lines[i:i]=['    notation_region     ::= ("prefix" | "infix") expression_region','    // The enclosing parser delimits expression_region; nested groups retain their own boundaries.',''];break
# Some editions describe Expression as a semantic projection on atoms rather than an EBNF nonterminal.
else:
 lines.extend(['','    notation_region     ::= ("prefix" | "infix") expression_region','    // Expression region boundaries come from the common parser; mode selects semantic grouping.'])
eb['text']='\n'.join(lines)
put(gr,json.dumps(d,ensure_ascii=False,indent=2)+'\n')
b=P('provenance/semantics-book.md');s=get(b);spl=s.split('<a id="expression-structural-grouping"></a>');assert len(spl)==3
for i,l in [(1,'ru'),(2,'en')]:
 j=spl[i].index('\n\n'); nxt=spl[i][j:];j+=len(nxt)-len(nxt.lstrip('\n'))
 # Keep the main section introduction adjacent to its heading, then give the notation its own anchor.
 j=spl[i].index('\n\n',j)
 head={'en':'#### Local prefix and infix notation','ru':'#### Локальная префиксная и инфиксная запись'}[l]
 spl[i]=spl[i][:j]+'\n\n<a id="expression-notation"></a>\n'+head+'\n\n'+notation[l]+'\n\n'+example[l]+spl[i][j:]
put(b,'<a id="expression-structural-grouping"></a>'.join(spl))
build_docs.main()
# Render only working outputs using the repository's unmodified renderer and the archived original sources.
scratch=P('build2/astra-tensor-20261127/sem-render').resolve()
for name in ['docs/spec','provenance/semantics-sources']:(scratch/name).mkdir(parents=True,exist_ok=True)
for f in ['provenance/semantics-book.md','docs/spec/LMX_semantics.ru.md','docs/spec/LMX_semantics.en.md','provenance/semantics-sources/l1.txt','provenance/semantics-sources/older.txt']:shutil.copyfile(f,scratch/f)
build_semantics.ROOT=scratch;build_semantics.build(False)
for l in ('ru','en'):
 f=f'docs/spec/LMX_semantics.{l}.md';shutil.copyfile(scratch/f,f)
build_semantics.ROOT=P.cwd();build_semantics.build(True)
algo='docs/spec/EXPRESSION_ALGORITHM.md';s=get(algo);key='## 1.';pos=s.index(key)
s=s[:pos]+"""<a id="expression-notation"></a>
## Операторы режима `prefix` и `infix`

"""+notation['ru']+'\n\n'+example['ru']+"""

| Проверяемая форма | Наблюдение до исполнения |
| --- | --- |
| `prefix (op (lo a b) (hi c d))` с разными приоритетами `lo` и `hi` | У `op` отсутствует левый атом и есть два правых поддерева. Перестановка значений `PRIORITY` дерево не меняет. |
| `infix (a + b * c)` и `infix ((a + b) * c)` | В первом выражении корень `+`, во втором `*`. |
| `prefix (op a (infix (b + c * d)))` | Обычное связывание вложено в один правый аргумент; далее снова действует внешний режим. |
| Индекс или срез с вложенной областью режима | Следующей позицией и разделителем владеет вызывающий подпарсер. При разборе счётчик эффектов равен нулю. |
| Префиксная последовательность допускает два разбиения по известным договорам | Ранний отказ; явные скобки выделяют требуемые применения. Некорректный порядок `a op b` в строгой области получает синтаксический отказ. |

При подготовке режима сохраняются роли RAW/PLACE/TYPE/DATA, востребованность, правило графового атома-ссылки и приём по шаблону `satisfies`. Имена методов, пути, компактные вызовы и разделители принадлежат основному парсеру. Режиму достаточно признака области в общем группировщике; запись `prefix` в числовую шкалу `sys\\priority` дала бы неверное связывание в строгой области. Исполнительные примеры ожидают проверки общей производственной связкой.

"""+s[pos:];put(algo,s)
p='docs/spec/EXPRESSION_GROUPING.md';s=get(p);pos=s.index('## 1.');put(p,s[:pos]+"""Скобки задают границы групп. В области `prefix` применяется строгая префиксная запись, в области `infix` — обычные приоритеты LMX. Обе используют то же дерево и шаблон операнда. [Границы режима и контрольные деревья](EXPRESSION_ALGORITHM.md#expression-notation).

"""+s[pos:])
print('Notation documented and checked in paired sources.')
