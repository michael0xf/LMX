"""Write the HTTP application's public table from the stdio adapter at build time."""
import json
from pathlib import Path
import runpy


def literal(text):
    # Escape Mix marks too, as in mcp/agent/generator/publish.lm2.
    return '"' + ''.join(f'\\{c:03o}' if c in b'{}"\\' or not 32 <= c < 127 else chr(c)
                         for c in text.encode()) + '"'


here = Path(__file__).resolve().parent
tools = runpy.run_path(str(here / 'agent.py'))['TOOLS']
print((here / 'mix.lm2').read_text(encoding='utf-8'), end='')
print('    table:\n        fill:')
for tool in tools:
    schema = tool['inputSchema']
    edit = int('requestId' in schema['required'])
    fields = [tool['name'], 'TreeClient.command.run', tool['description'],
              json.dumps(schema, ensure_ascii=False, separators=(',', ':'))]
    print(r'            McpActions.add\schema(' + ' '.join(map(literal, fields)) + f' {edit})')
