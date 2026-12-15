import csv, shutil, sys
from pathlib import Path
sys.path.insert(0, ".")
import rec71
HAIKU = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku")
PART6 = HAIKU / "part6"
MAP = {
 "private_binding.lm3": "private_binding.v71.lm3",
 "received_assignment_preflight_refused.lm3": "received_assignment_preflight_refused.v71.lm3",
 "receiver_actual_order.lm3": "receiver_actual_order.v71.lm3",
 "receiver_args_refused.lm3": "receiver_args_refused.v71.lm3",
 "receiver_colon_refused.lm3": "receiver_colon_refused.v71.lm3",
 "receiver_forms.lm3": "receiver_forms.v71.lm3",
 "receiver_inert_group.lm3": "receiver_inert_group.v71.lm3",
 "receiver_name_refused.lm3": "receiver_name_refused.v71.lm3",
 "root_computed_early_refused.lm3": "root_computed_early_refused.v71.lm3",
 "sc_nested_emitted_body.lm3": "sc_nested.v71.lm3",
 "selector_escaped.lm3": "selector_escaped.v71.lm3",
 "trailer_return_named.lm3": "trailer_return_named.v71.lm3",
}
MAP.update({"path_context_alias_after_call.lm2": "g2pc/path_context_alias_after_call.v71.lm3", "path_context_alias_chain.lm2": "g2pc/path_context_alias_chain.v71.lm3", "path_context_alias_reassigned.lm2": "g2pc/path_context_alias_reassigned.v71.lm3", "path_context_rhs_call_once.lm2": "g2pc/path_context_rhs_call_once.v71.lm3"})
dec = rec71.load()
import glob
for name in dec:
    if name not in MAP:
        c = sorted(Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6/d71").rglob(name.replace(".lm3", "") + ".v71.lm3")) or sorted(Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6/d71").rglob(name.replace(".lm3", "") + ".lm3"))
        if c:
            MAP[name] = str(c[0])
cards = (PART6 / "cards.tsv").read_text(encoding="utf-8").split(chr(10))
hdr = cards[0].split(chr(9))
ix = {k: i for i, k in enumerate(hdr)}
rows = [l.split(chr(9)) for l in cards[1:] if l.strip()]
for name, d in dec.items():
    batch = d["batch"]
    src = Path(MAP[name]) if name in MAP else None
    if src and src.exists():
        dst = PART6 / "attempts" / batch / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        if d["class"] == "A":
            out = HAIKU / "batches" / batch / "selfbuild" / "tests" / "graph" / name
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, out)
    dpath = PART6 / "attempts" / batch / "decision.tsv"
    if dpath.exists():
        drows = list(csv.reader(dpath.open(encoding="utf-8"), delimiter=chr(9)))
        head, body = drows[0], drows[1:]
        hit = 0
        for r in body:
            if r[1] == name:
                r[3], r[4], r[5], r[6], r[7] = d["attempt"], d["values"], d["class"], d["route"], d["example"]
                hit += 1
        if hit:
            with dpath.open("w", encoding="utf-8", newline=chr(10)) as f:
                for r in [head] + body:
                    f.write(chr(9).join(r) + chr(10))
    for r in rows:
        if Path(r[ix["path"]]).name == name and r[ix["batch"]] == batch:
            r[ix["class"]] = d["class"]
(PART6 / "cards.tsv").write_text(chr(10).join([cards[0]] + [chr(9).join(r) for r in rows]) + chr(10), encoding="utf-8", newline=chr(10))
print("finalized", len(dec))
