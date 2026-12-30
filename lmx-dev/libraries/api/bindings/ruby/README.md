# Ruby · LMX ABI 1

Use Ruby 3 or newer with Fiddle. Set `LMX_LIBRARY` to the absolute path of
the Embedded shared library and run `ruby test.rb` from this directory.

~~~ruby
require_relative 'lmx'
LMX::Context.open do |c|
  doc = c.read("count: 0\n")
  doc.put_long('count', 1)
  puts doc.dumps
  puts c.message_text(<<~LMX)
    message:
        id: "list-1"
        limit: 7200000
        expression:
            invoke:
                method: "tools/list"
  LMX
end
~~~

Make sequential calls in one block to preserve actor state. The optional
`limit` in milliseconds can only raise the actor limit. `message_text`
copies the UTF-8 reply and releases its temporary values. Use `message`
for access to individual fields. The block releases all remaining values
at exit. Call `release` earlier in a loop. `view` copies a binary string.
Positions and occurrences start at zero.

Use `operation`, `bind` and `invoke` for native operations and attached
methods. Pass `nil` to omit an argument and `c.create(LMX::NULL)` for an
explicit LMX null. `loader_check` and `loader_apply` return loader exit codes.
