# candidate sources for the branches that still say 99: one file each in probe/
import io,sys
P='dev/k3-work/fifth/probe/'
C=['{a} .','{a} . .','a\n{a} .','a +:b','a + :b','-:x','1:x','"s":x','a]:x','1 :-x','x[1] :y','+ ?b','a +?b','@(2)(3)','[](2)(3)(4)','@(N)(x)y','[](name)(x)','@[](n)(x)',
   'x :(a b) 5','x :a(1)(2) 5','x :()5','x :("a") 5','x :`a`\\b 5','x :[]T(1) x','f() g(','%%','%:','a %b','#"','#,','#;','x #)','{a} #','@#','a@.','a@ .','@x@','1{# c}x','1{# c}.','1{a}b']
with open(P+'list.txt','wb') as l:
    for i,c in enumerate(C,1):
        open(P+'c%d.lmx'%i,'wb').write((c+'\n').encode())
        l.write(b'lmx-dev/kernel-3/tests/c%d.lmx\n'%i)
