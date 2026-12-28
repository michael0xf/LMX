# apply_spec.py ROOT: the fence of a raw file comment is a line of `#`, not of `*` (the author, 28 December 2026). To be laid together with kernel 231, NOT before: the released reader knows `***`.
# docs/spec/LMX_grammar.{en,ru}.md and provenance/grammar.json; afterwards tools/docs_spec_manifest.py ROOT fix. The historical excerpts with asterisks are quotations and stay.
import sys,json
R=sys.argv[1].rstrip('/')+'/'
EN=[("A raw file fence is a line of N asterisks `*`, where 3 ≤ N ≤ 80, starting in column 0.","A raw file fence is a line of N hash signs `#`, where 3 ≤ N ≤ 80, starting in column 0."),
 ("A run of M asterisks with M > N produces M − 1 asterisks in the text without closing the comment; a shorter run remains whole. The text stays in the graph, and the closing fence is required.",
  "A run of M hash signs with M > N produces M − 1 hash signs in the text without closing the comment; a shorter run remains whole. The text stays in the graph, and the closing fence is required.\n\nA line of one or two hash signs, of more than 80, an indented one, or one with text after the hash signs is not a fence and is read by the general rules of the `#` sign."),
 ('::= exactly N "*" characters at column 0','::= exactly N "#" characters at column 0')]
RU=[("Сырая файловая ограда — строка из N звёздочек `*`, где 3 ≤ N ≤ 80, начиная с колонки 0.","Сырая файловая ограда — строка из N решёток `#`, где 3 ≤ N ≤ 80, начиная с колонки 0."),
 ("Серия из M звёздочек при M > N даёт M − 1 звёздочек в тексте и не закрывает комментарий; более короткая серия сохраняется целиком. Текст остаётся в графе, а закрывающая ограда обязательна.",
  "Серия из M решёток при M > N даёт M − 1 решёток в тексте и не закрывает комментарий; более короткая серия сохраняется целиком. Текст остаётся в графе, а закрывающая ограда обязательна.\n\nСтрока из одной или двух решёток, из более чем 80, с отступом или с текстом после решёток оградой не является и читается по общим правилам знака `#`.")]
BLOCK=[('raw_block_content("*", N)','raw_block_content("#", N)')]
def ed(f,prs,js,n=1):
    s=open(R+f,encoding='utf-8',newline='').read()
    for a,c in prs:
        if js:
            for asc in (False,True):
                x=json.dumps(a,ensure_ascii=asc)[1:-1]
                if s.count(x)==n: s=s.replace(x,json.dumps(c,ensure_ascii=asc)[1:-1]); break
            else: raise SystemExit((f,'json',a[:80]))
        else:
            assert s.count(a)==n,(f,s.count(a),a[:80]); s=s.replace(a,c)
    if js: json.loads(s)
    open(R+f,'w',encoding='utf-8',newline='').write(s)
ru=open(R+'docs/spec/LMX_grammar.ru.md',encoding='utf-8').read(); i=ru.index('raw_comment_fence(N)\n                        ::= '); line=ru[ru.index('::= ',i):ru.index('\n',ru.index('::= ',i))]
same=(line==EN[2][0])
if not same: RU.append((line,line.replace('"*"','"#"')))
ed('docs/spec/LMX_grammar.en.md',EN+BLOCK,False); ed('docs/spec/LMX_grammar.ru.md',RU+BLOCK+([EN[2]] if same else []),False)
ed('provenance/grammar.json',EN[:2]+RU,True); ed('provenance/grammar.json',BLOCK+([EN[2]] if same else []),True,2)
if not same: ed('provenance/grammar.json',[EN[2]],True)
print('the fence of hash signs lies in docs/spec')
