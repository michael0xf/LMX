from pathlib import Path

plain = "Model:\n    n :int 7\n    m :int 13\n"
independent = "independent:\n    Model:\n        n :int 7\n        m :int 13\n"
method = r"""Model:
    n :int 7
    bump:
        return: int
        run:
            Out\k += 2
            return: Out\k
"""
owner = "Out:\n    j :int 23\n    k :int 11\n    last :int 59\n"
for n in (10, 750):
    spare = "".join(f"Spare{j:04d} :int {1000+j}\n" for j in range(n))
    Path(f"plain{n}.lm2").write_text(plain + spare)
    Path(f"ind{n}.lm2").write_text(independent + spare)
    Path(f"named{n}.lm2").write_text(method + spare + owner)
