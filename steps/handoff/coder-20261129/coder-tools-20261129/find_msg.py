# coder: print the cross-session messages of the session transcript whose Request ID contains NEEDLE (latest first).
#   python -I find_msg.py TRANSCRIPT NEEDLE [MAX_CHARS]
import io
import json
import sys

path, needle = sys.argv[1:3]
limit = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
found = []
for line in io.open(path, encoding='utf-8', errors='replace'):
    if needle not in line:
        continue
    try:
        obj = json.loads(line)
    except ValueError:
        continue
    content = obj.get('message', {}).get('content')
    texts = []
    if isinstance(content, str):
        texts = [content]
    elif isinstance(content, list):
        for part in content:
            if isinstance(part, dict) and part.get('type') == 'text':
                texts.append(part.get('text', ''))
            elif isinstance(part, dict) and part.get('type') == 'tool_result':
                block = part.get('content')
                if isinstance(block, str):
                    texts.append(block)
                elif isinstance(block, list):
                    texts += [b.get('text', '') for b in block if isinstance(b, dict)]
    for text in texts:
        if needle in text and 'Request' in text and text not in found:
            found.append(text)
print('messages found:', len(found))
if found:
    print(found[-1][:limit])
