# frozen_string_literal: true

require_relative 'lmx'

def rejected
  yield
  raise 'expected LMX error'
rescue LMX::Error
  nil
end

old = LMX::Context.open do |c|
  raise unless c.abi == 1 && c.loader_check == 0
  doc = c.read("count: 0\n")
  doc.put_long('count', doc.get('count').as_long + 1)
  raise unless doc.dumps.strip == 'count: 1'
  doc.put('title', c.text('ёж'))
  raise unless doc.get('title').view == 'ёж'.b
  doc.append('tag', c.integer(2))
  doc.append('tag', c.integer(3))
  raise unless doc.nth('tag', 1).as_long == 3 && doc.key(1).view == 'title'
  doc.erase(1)
  raise unless doc.count == 3 && doc.kind == LMX::STRUCT && doc.at(1).as_double == 2.0
  a = c.create(LMX::ARRAY)
  a.append(nil, c.real(2.5))
  raise unless a.at(0).as_double == 2.5 && c.bool(true).as_long == 1
  bytes = c.bytes("\0\xff".b)
  copy = bytes.view
  bytes.release
  raise unless copy == "\0\xff".b
  rejected { doc.get('absent') }
  raise unless c.status == 1 && c.diagnostic.get('code').as_long == 1
  rejected { c.operation('missing') }
  rejected { doc.bind('missing') }
  rejected { doc.invoke([a]) }
  request = "message:\n    id: \"list-1\"\n    limit: 7200000\n    expression:\n        invoke:\n            method: \"tools/list\"\n"
  %w[first second third].each do |id|
    response = c.message_text(request.sub('list-1', id))
    raise unless response.include?('catalogue') && response.include?(%(correlation("#{id}")))
  end
  doc
end

begin
  old.count
  raise 'expected released value'
rescue IOError
end
puts 'PASS Ruby'
