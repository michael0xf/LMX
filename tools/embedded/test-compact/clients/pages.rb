require_relative 'lmx'

LMX::Context.open do |ctx|
  doc = ctx.read("pages: 41\n")
  doc.put_long('pages', doc.get('pages').as_long + 1)
  output = doc.dumps.strip
  raise output unless output == 'pages: 42'
  begin
    ctx.message_text(<<~LMX)
      message:
          id: "compact"
          expression:
              invoke:
                  method: "tools/list"
    LMX
    raise 'Unexpected tools/list reply'
  rescue LMX::Error => e
    raise unless e.code == 12 # LMX_UNAVAILABLE
  end
  puts output
end
