# apply.py KERNELFOLDER, over left-known: a refusal told after the methods that only a field names were put on the list is not the last word. Where no one of them was refused by
# its own walk (the assembly of the unit refused, or the code of the program itself), the program is translated once more without them: a method that no code calls can't take the program down
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('unit.lm2',('''                    # the walk was stopped among them, by what no method answers for: none of them is written
                    if: state\\aimed_walked = 0
''','''                    # the walk was stopped among them by what no method answers for, or all was walked and the refusal is of the assembly or of the program itself: none of them is written,
                    # and the program is judged without them
                    if: state\\aimed_walked = 0 || arena\\aimed_again = 0
'''))
print('assembly-refusal lies')
