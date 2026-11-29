# Working tool of coder: print the last shell commands of the session transcript that hold every word given.
#   python -I find_command.py TRANSCRIPT WORD [WORD...]
import io
import json
import sys

path = sys.argv[1]
words = sys.argv[2:]
hits = []
for line in io.open(path, encoding="utf-8"):
    try:
        obj = json.loads(line)
    except ValueError:
        continue
    message = obj.get("message") or {}
    content = message.get("content")
    if not isinstance(content, list):
        continue
    for part in content:
        if not isinstance(part, dict) or part.get("type") != "tool_use":
            continue
        name = part.get("name") or ""
        if "bash" not in name.lower():
            continue
        command = (part.get("input") or {}).get("command") or ""
        if all(word in command for word in words):
            hits.append(command)
for command in hits[-2:]:
    print("=" * 60)
    print(command[:3000])
print("hits: %d" % len(hits))
