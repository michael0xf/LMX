# apply.py JSPARSERFOLDER: the grouping of a path by the table of operations, as the kernel's Reader has it (LMX_grammar: «To dereference the whole selected path, use `(S\p)@`»). expression.mjs, by words
import sys,os
p=os.path.join(sys.argv[1],'expression.mjs'); t=open(p,encoding='utf-8').read()
def lay(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:80]); t=t.replace(o,n)
lay(r'''  step(separator) {
''',r'''  // A postfix sign takes the operand it adjoins. `@` binds more tightly than the path, so behind a step it belongs to that step: `S\\p@` is `S\\(p@)`
  postfixed(operand, signs) {
    while (this.peek() && signs.includes(this.peek().text) && attached(this.previous(), this.peek())) {
      const token = this.take();
      operand = new Expr("postfix", token.text, [operand], token);
    }
    return operand;
  }
  step(separator) {
    return this.postfixed(this.stepOperand(separator), ["@"]);
  }
  // `\` in the position of a prefix is the lexical scope, and binds less tightly than the path and the postfix signs behind it: `\f\g++` is `\((f\g)++)`
  lexicalPath(token) {
    let inner = this.step(token), next = this.peek();
    // the path and `++`, `--` stand on one level and are taken from the left
    while (next && ["\\", "@", "++", "--"].includes(next.text) && attached(this.previous(), next)) {
      if (next.text === "\\") { this.take(); inner = this.joinedPath(inner, this.step(next), next); }
      else inner = this.postfixed(inner, [next.text]);
      next = this.peek();
    }
    const scope = new Expr("lexical_scope", null, [], token);
    return inner.kind === "path"
      ? new Expr("path", "\\", [scope, ...inner.args], token) : this.joinedPath(scope, inner, token);
  }
  stepOperand(separator) {
''')
lay(r'''    if (PREFIX.has(token.text)) {
      this.pos -= 1;
''',r'''    // any sign here stands where an operand is awaited: it is a prefix one, and `\\` is one of them
    if (PREFIX.has(token.text) || token.text === "\\") {
      this.pos -= 1;
''')
lay(r'''      left = new Expr("lexical_scope", null, [], token);
      if (attached(token, this.peek())) left = this.joinedPath(left, this.step(token), token);
''',r'''      left = attached(token, this.peek()) ? this.lexicalPath(token) : new Expr("lexical_scope", null, [], token);
''')
lay('''        if (DEREF_BP < minimum) break;
''','''        // `++` and `--` stand with the path in the table, `@` above it
        if ((op === "++" || op === "--" ? PATH_BP : DEREF_BP) < minimum) break;
''')
lay(r'''      if (!this.peek() || this.peek().text === "\\") return new Expr("name", "@", [], token);
''','''      if (!attached(token, this.peek())) return new Expr("name", "@", [], token);
''')
lay('''      : formFor(this.operators, token, "prefix") ? USER_BP + 1 : 170;
''','''      // LMX_semantics: the power binds, on its left, more tightly than unary `+`, `-` and `~` alone
      : formFor(this.operators, token, "prefix") ? USER_BP + 1 : ["+", "-", "~"].includes(token.text) ? 170 : 200;
''')
open(p,'w',encoding='utf-8').write(t); print('expression.mjs 6')
