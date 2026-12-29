# marks_sealed.py KERNEL3: over base234 (234cm). THE MARKS OF THE MODIFIERS ARE SEALED WITH THE GRAPH OF THE KERNEL. The one method that reads the kernel into the sealed chain (fifth, static/apply_sealed.py) took the
# body of the start as 234A had it, before the tables of the modifiers lay in it, so the two lines that move the sets behind the arena were lost: the sets stayed in the mutable root while their records lie in
# sealed chunks, and the first collection of the tool refused them («the boundary of the launch Message refused», exit 70) (mac-opus, 29 December 2026)
import os,sys
p=os.path.join(sys.argv[1],'kernel','splice.lm2'); s=open(p,encoding='utf-8',newline='').read()
a='                Retention\\arena_to_int\\close(arena)\n'
if s.count(a)!=1: sys.exit('splice.lm2: %d places of the seal'%s.count(a))
if 'marks_behind' in s: sys.exit('already laid')
s=s.replace(a,a+'''                # the sets of the modifiers are asked behind the arena's own from here on (kernel/modifier_marks.lm2)
                arena\\marks_behind := (roots\\marked)@
                (roots\\marked)@ := 0
''')
# the marks that the arena had before the kernel is read are made again inside the run, as its other tables are
b='                older_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)\n'
if s.count(b)!=1: sys.exit('splice.lm2: %d places of the older tables'%s.count(b))
s=s.replace(b,b+'''                older_marks :@KernelLmx (cast: (@KernelLmx) (roots\\marked)@)
                (roots\\marked)@ := 0
                ModifierMarks\\arena_donor_to_int\\joined(arena older_marks)
''')
open(p,'w',encoding='utf-8',newline='').write(s); print('the marks of the modifiers are sealed with the graph of the kernel')
