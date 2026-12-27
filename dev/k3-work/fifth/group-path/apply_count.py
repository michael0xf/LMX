# apply_count.py KERNEL_FOLDER (a TRIAL, never for a share): apply_group.py with the refusal replaced by a line in /tmp/k3-fifth-steps.log - source module, method, the
# group's TYPE word and the name - so that one translation of everything counts every step over a group.
import io, sys, subprocess, os
K = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
subprocess.check_call([sys.executable, "-I", os.path.join(here, "apply_group.py"), K])
p = K + "/walk.lm2"
s = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
def sub(old, new):
    global s
    assert s.count(old) == 1, (old[:80], s.count(old))
    s = s.replace(old, new)
sub("""                                    if: group_word != 0 && group_word != passed_word
                                        state\\wanted := name
                                        return: Walk\\state_rule_to_int\\refuse(state "a field of a declaring group is reached through the group's TYPE word, as S\\\\int\\\\x")
""", """                                    if: group_word != 0 && group_word != passed_word
                                        Walk\\state_word_name_to_int\\logged(state group_word name)
""")
sub("""        state_container_name_to_ref_lmx:
""", """        state_word_name_to_int:
            state :@WalkState
            word :@KernelLmx
            name :@KernelLmx
            return: int
            logged:
                out :@c.FILE c.fopen("/tmp/k3-fifth-steps.log" "a")
                if: out = 0
                    return: 0
                module :@KernelLmx state\\group
                while: module != 0
                    said :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) module))
                    if: said != 0 && length(said) > 9U && Memory\\left_right_count\\compare((cast: (@char) said\\storage) "lmx_file_" 9U) = 0
                        break
                    module := module\\parent
                file :@KernelLmx 0
                if: module != 0
                    file := Names\\arena_address\\lookup(state\\arena (cast: (@) module))
                method :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) state\\method))
                if: file != 0
                    c.fprintf(out "%.*s\\t" (cast: (int) length(file)) (cast: (@char) file\\storage))
                else:
                    c.fprintf(out "?\\t")
                if: method != 0
                    c.fprintf(out "%.*s\\t" (cast: (int) length(method)) (cast: (@char) method\\storage))
                else:
                    c.fprintf(out "?\\t")
                c.fprintf(out "%.*s\\t%.*s\\n" (cast: (int) length(word)) (cast: (@char) word\\storage) (cast: (int) length(name)) (cast: (@char) name\\storage))
                c.fclose(out)
                return: 0
        ---
        state_container_name_to_ref_lmx:
""")
# compound heads count too (fable_pc, 27 December: a group gives no direct name whatever its head)
sub("""                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && head != 0 && Printer\\arena_name\\composite(arena head) = 0
                        if: Types\\arena_bytes_description\\get(arena (cast: (@char) head\\storage) length(head)) != 0
                            met :c.NameHit sys.c\\zero(c.NameHit)
""", """                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && head != 0
                        compound :int (cast: (int) (Printer\\arena_name\\composite(arena head) != 0))
                        if: compound = 0 && length(head) != 0U
                            first :char ((cast: (@char) head\\storage))@
                            compound := (cast: (int) (first = '@' || first = '['))
                        if: compound != 0 || Types\\arena_bytes_description\\get(arena (cast: (@char) head\\storage) length(head)) != 0
                            met :c.NameHit sys.c\\zero(c.NameHit)
""")
# the head written by its parts is printed as what it is
sub("""                c.fprintf(out "%.*s\\t%.*s\\n" (cast: (int) length(word)) (cast: (@char) word\\storage) (cast: (int) length(name)) (cast: (@char) name\\storage))
""", """                if: Printer\\arena_name\\composite(state\\arena word) != 0
                    c.fprintf(out "compound\\t%.*s\\n" (cast: (int) length(name)) (cast: (@char) name\\storage))
                else:
                    c.fprintf(out "%.*s\\t%.*s\\n" (cast: (int) length(word)) (cast: (@char) word\\storage) (cast: (int) length(name)) (cast: (@char) name\\storage))
""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok trial count")
