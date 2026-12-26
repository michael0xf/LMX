# python3 books.py <repository> <folder to make> : the programs of dev/k3-work/astra-web/books as cases, <folder>/<name>/p and <folder>/rows.tsv (the five columns of the acceptance table).
# The shape of a case is that of books/check.py for the direct call: the root is `Probe\run()`, or `Probe.run()` with the example as a package where it imports the layout.
import csv, pathlib, sys
repo, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); books = repo / 'dev/k3-work/astra-web/books'
rows = []
for table in ('STATEMENTS.tsv', 'OPERATORS-218.tsv'):
    with (books / table).open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['program'] == '-' or not (books / r['program']).is_file(): continue
            name = r['program'][:-4].replace('/', '_'); p = out / name / 'p'; source = (books / r['program']).read_text(encoding='utf-8')
            kind, root = ('packages', 'Probe.run()\n') if 'import: @layout' in source else ('program', 'Probe\\run()\n')
            (p / 'examples').mkdir(parents=True, exist_ok=True)
            (p / 'examples/probe.lm2').write_text(source, encoding='utf-8'); (p / 'program.lm2').write_text(root)
            (p / 'recipe.lm2').write_text(f'recipe:\n    {kind}: examples\n    product: "lmx.c"\n    checks:\n')
            rows.append('\t'.join((name, r['program'], '-', r['expected'] or '?', r['rule'])))
(out / 'rows.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8'); print(len(rows), 'programs')
