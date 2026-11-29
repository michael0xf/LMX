# Print the pinned expectation of parser-suite cases (name substrings as arguments).
# usage: exp_show.py EXPECTATIONS_JSON NAME_SUBSTRING...
import json
import sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
for sub in sys.argv[2:]:
    for i in d:
        if sub in i["path"]:
            print("==", i["path"], "exit", i["exit"])
            print("authority:", i.get("authority", "")[:300])
            for k, v in i.items():
                if k not in ("path", "exit", "authority"):
                    print(k + ":", json.dumps(v, ensure_ascii=False)[:1500])
            print()
