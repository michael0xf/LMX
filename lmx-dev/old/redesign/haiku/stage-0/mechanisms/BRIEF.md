# Brief: mechanism groups for one batch of stage modules (stage 0, section 2)

Scratch folder (all inputs): C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/h33
Repository (read only): C:/Nyasha_Planet/LMX

## Step 0: MCP check (required before any work)

Load and call the lmx-dev service status tool: ToolSearch with query "select:mcp__lmx-dev__service_status", then call
mcp__lmx-dev__service_status. If the tool is not available or does not answer, stop at once: reply exactly
"MCP not connected; no work done" and write no file. Only a connected lmx-dev server allows this work.

## Inputs

- batches/batchNN.txt (NN is your batch number): for each module, the outline of its top-level items. One row per item:
  id (M1, M2, ... per module), kind (fn, sub, predef, include, define, table, ...), name, start, end (line numbers in the module
  file), lines, comment (the # comment directly above the item, if any). Items cover every code line of the module.
- modules/<module with / replaced by __> : the module source. Read only the line ranges you need to decide an ambiguous group.
- ref/components.tsv: the 13 components of the new kernel (CORE §0.4) with what each holds.
- ref/ban.tsv: the ban list. "CORE 0.2 #n" are the 13 bullets of CORE §0.2 (what the new kernel never contains); "BANNED x"
  are the carrier identifiers the form gate refuses.
- ref/draft.tsv: the groups of the kernel draft (lmx-dev/kernel-draft/kernel/*.lm2): file, path (Group\sub\method), start, end,
  leaf (yes = a method, no = a group).
- ref/porting.tsv: per runtime module (src/l2src) from lmx-dev/kernel-draft/module-ledger.json: transfer_state, mapping_state,
  proposed components, draft APIs. Tools modules are not in it.
- For the 25 modules already reconciled, lmx-dev/kernel-draft/PORTING-RECONCILIATION.md has rows per old file (carried,
  changed, dropped, queued). Use it when a row names the same mechanism as your group.

## Outputs (write exactly these two files; no other file; no git)

1. out/batchNN.tsv — TAB-separated, first line exactly:
   module	group	items	purpose	component	draft	disposition	basis
   - module: as in the batch file, e.g. src/l2src/convert.lm2
   - group: G1, G2, ... in file order, per module
   - items: M<first>-M<last>, or M<n> for one item. The groups of a module cover M1 to the last item with no gap and no
     overlap, in order.
   - purpose: one short Russian phrase (at most 15 words) saying what the mechanism does.
   - component: one of arena, types, records, names, parser, graph, expression, binding, translator, l1, cdoor,
     interpreter, thread; or tool (build tooling, CORE §0.3 tool/); or open (no destination fits).
   - draft: the draft path(s) that already implement this mechanism, written file:path exactly as in ref/draft.tsv
     (several separated by " | "), or - . Give a path only when the draft group has the same purpose.
   - disposition: carried (the draft implements the mechanism completely), partial (the draft implements part; say which
     part in purpose), queued (destination known, not in the draft yet), discarded (the carrier is banned), open (question).
   - basis: discarded: "CORE 0.2 #n" (n = 1..13) or "BANNED x" exactly as in ref/ban.tsv, or "GATE predef:" for predef:
     lines. open: Q<k> with the question in out/batchNN.questions.tsv. queued, carried, partial: "PORTING <transfer>/<mapping>"
     from ref/porting.tsv for runtime modules, or - for tools modules. tool groups: "CORE 0.3".
2. out/batchNN.questions.tsv — TAB-separated, first line: module	question_id	question. question_id is Q1, Q2, ... unique in
   the batch. Every open group cites one. A question states what is unclear and what would settle it.

## Rules

- Work by mechanisms, not by single functions: group consecutive items that serve one purpose (a family of helpers with a
  shared prefix, one record's accessors, one block of conversions). Typically 3 to 25 items per group.
- Never guess a destination. When the name and the purpose do not clearly match one component, use open and write the
  question. An open question is the correct answer for an unclear mechanism.
- Check every group against CORE §0.2 (ref/ban.tsv "CORE 0.2 #n") and the BANNED identifiers. A banned carrier is discarded
  with that bullet or identifier, and its code is not carried over.
- predef: lines are refused in new code by the gate: disposition discarded, basis GATE predef:.
- include: lines name C headers. C declarations are printed by the receivers of cdoor (CORE §0.5): component cdoor,
  disposition queued, unless the group only holds includes that the new line never needs (then say so in purpose and
  name the reason in a question).
- Tools modules (tools/*.lm2): build tooling belongs to component tool (basis CORE 0.3). Documentation checkers and
  the documentation pipeline have no component in CORE: component open with a question.
- Copy draft paths from ref/draft.tsv exactly; never invent a draft path.
- Read the module source only where a name is ambiguous. Do not read whole modules.
- Finish by checking your own outputs: every module of the batch has groups covering its items with no gap; each open
  group has a question. Report the number of groups, the number of items covered, and the open questions in one short
  message. Do not commit and do not edit any other file.
