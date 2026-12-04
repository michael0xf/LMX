from pathlib import Path
import argparse
import csv

root=Path("build2/opus-lw")
candidate="sol-expression-operators-20261203-211259"
reference="s5i03"


def verdicts(label):
    return {
        path.stem:path.read_text(encoding="utf-8").strip()
        for path in (root/label).glob("graph-part*/graph-rows/*.verdict")
    }


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("output",type=Path)
    args=cli.parse_args()
    old,current=map(verdicts,(reference,candidate))
    needed={key for key in old.keys()&current.keys()
            if old[key].startswith("exit 0 ") and not current[key].startswith("exit 0 ")}
    lists=sorted(Path("dev/acceptance/a4-wide").glob("graph-full-*.tsv"))
    count=0
    with args.output.open("x",encoding="utf-8",newline="") as dst:
        for part in lists:
            with part.open(encoding="utf-8",newline="") as stream:
                for i,row in enumerate(csv.reader(stream,delimiter="\t")):
                    if (i==0 and part==lists[0]) or (i>0 and row[0] in needed):
                        csv.writer(dst,delimiter="\t",lineterminator="\n").writerow(row)
                        count+=i>0
    if count!=len(needed):
        raise ValueError(f"{len(needed)} candidates but {count} list rows")
    print(f"{count} mapped from {len(current)} completed candidate rows.")


if __name__=="__main__":
    main()

