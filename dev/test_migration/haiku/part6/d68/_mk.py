from pathlib import Path
NL = chr(10)
s = Path("sub_error.v68.lm3").read_text(encoding="utf-8")
Path("sub_error.control.lm3").write_text(s.replace("count := 1 / 0", "count := 1 / 1"), encoding="utf-8", newline=NL)
t = Path("struct_launch_operand_root.v68.lm3").read_text(encoding="utf-8")
Path("struct_launch_operand_root.control.lm3").write_text(t.replace("r := s()", "r := s" + chr(92) + "k"), encoding="utf-8", newline=NL)
print("controls written")
