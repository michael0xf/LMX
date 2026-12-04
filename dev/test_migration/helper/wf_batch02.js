export const meta = {
  name: 'batch02-classify',
  description: 'Classify 20 batch-02 migration test files (cataloguing only; rewrites stay with helper)',
  phases: [{ title: 'Classify' }],
}
const input = JSON.parse(args.input)
const SCHEMA = {
  type: 'object',
  properties: {
    path: { type: 'string' },
    purpose: { type: 'string' },
    forms: { type: 'array', items: { type: 'object', properties: {
      line: { type: 'integer' }, text: { type: 'string' }, kind: { type: 'string' } },
      required: ['line', 'text', 'kind'] } },
    class: { type: 'string' },
    rules: { type: 'array', items: { type: 'string' } },
    area_names: { type: 'array', items: { type: 'string' } },
    node_lines: { type: 'array', items: { type: 'integer' } },
    entry_column: { type: 'string' },
    question: { type: 'string' },
    notes: { type: 'string' },
  },
  required: ['path', 'purpose', 'forms', 'class', 'rules', 'area_names', 'node_lines', 'entry_column', 'question', 'notes'],
}
const results = await parallel(input.paths.map((p) => () =>
  agent(input.prompt.replace('FILEPATH', p), { label: p.split('/').pop(), phase: 'Classify', schema: SCHEMA })
))
return results.filter(Boolean)
