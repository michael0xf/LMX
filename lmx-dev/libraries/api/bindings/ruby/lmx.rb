# frozen_string_literal: true

require 'fiddle/import'
require_relative 'abi'

module LMX
  NULL, BOOL, INTEGER, REAL, TEXT, BYTES, STRUCT, ARRAY, LINK, METHOD, RESOURCE, OTHER = (1..12).to_a

  class Error < StandardError
    attr_reader :code
    def initialize(code, message)
      @code = code
      super(message)
    end
  end

  module Types
    def self.key(text)
      raise ArgumentError, 'expected NUL-free string' unless text.is_a?(String) && !text.include?("\0")
      text.encode(Encoding::UTF_8)
    end

    def self.index(n)
      raise RangeError, 'outside size_t range' unless n.is_a?(Integer) &&
        n.between?(0, (1 << (8 * Fiddle::SIZEOF_SIZE_T)) - 1)
      n
    end

    def self.long(n)
      half = 1 << (8 * Fiddle::SIZEOF_LONG - 1)
      raise RangeError, 'outside C long range' unless n.is_a?(Integer) && n.between?(-half, half - 1)
      n
    end
  end

  # A block owns all remaining values, including temporary lookup results.
  class Context
    def self.open(path = ENV.fetch('LMX_LIBRARY'))
      raise ArgumentError, 'a block is required' unless block_given?
      context = new(path)
      begin
        yield context
      ensure
        context.close
      end
    end
    private_class_method :new

    def initialize(path)
      @api = Module.new
      @api.extend(Fiddle::Importer)
      @api.dlload(path)
      SIGNATURES.each { |sig| @api.extern(sig) }
      raise Error.new(18, 'LMX ABI 1 required') unless abi == 1
      @live = {}.compare_by_identity
      @ptr = @api.lmx_open(1)
      raise Error.new(9, 'Cannot open LMX') if @ptr.null?
    end

    def initialize_copy(_other)
      raise TypeError, 'LMX contexts cannot be copied'
    end

    def close
      return if @ptr.nil?
      @live.each_value { |p| @api.lmx_release(p) }
      @live.clear
      check(@api.lmx_close(@ptr))
      @ptr = nil
    end

    def abi = @api.lmx_abi
    def status = @api.lmx_status(pointer)
    def error = @api.lmx_error(pointer).to_s.force_encoding(Encoding::UTF_8)
    def diagnostic = own(@api.lmx_diagnostic(pointer))
    def read(s) = own(@api.lmx_read(pointer, s, s.bytesize))
    def message(s) = own(@api.lmx_message(pointer, s, s.bytesize))
    def message_text(s)
      reply = message(s)
      begin
        reply.dumps
      ensure
        reply.release
      end
    end

    def create(kind) = own(@api.lmx_new(pointer, kind))
    def integer(x) = own(@api.lmx_long(pointer, Types.long(x)))
    def real(x) = own(@api.lmx_double(pointer, x))
    def bool(x) = own(@api.lmx_bool(pointer, x ? 1 : 0))
    def text(s)
      s = s.encode(Encoding::UTF_8)
      own(@api.lmx_text(pointer, s, s.bytesize))
    end
    def bytes(s) = own(@api.lmx_bytes(pointer, s, s.bytesize))

    def operation(name, input = nil, options = nil)
      own(@api.lmx_do(pointer, Types.key(name), optional(input), optional(options)))
    end

    def loader_check = @api.lmx_loader_check
    def loader_list(folder: nil, online: false, consent: false)
      path = folder.nil? ? 0 : Types.key(folder)
      required = [0].pack('J')
      rc = @api.lmx_loader_list(path, online.equal?(true) ? 1 : 0, consent.equal?(true) ? 1 : 0, 0, 0, required)
      n = required.unpack1('J')
      raise Error.new(14, 'Cannot read module catalogue') unless rc.zero? && n.positive?
      bytes = "\0".b * n
      rc = @api.lmx_loader_list(path, 0, 0, bytes, n, required)
      raise Error.new(14, 'Cannot retrieve module catalogue') unless rc.zero?
      bytes.byteslice(0, required.unpack1('J') - 1).force_encoding(Encoding::UTF_8)
    end
    def loader_install(selection, folder: nil, online: false, consent: false)
      completed = [0].pack('J')
      rc = @api.lmx_loader_install(Types.key(selection), folder.nil? ? 0 : Types.key(folder),
                                   online.equal?(true) ? 1 : 0, consent.equal?(true) ? 1 : 0, completed)
      [rc, completed.unpack1('J')]
    end
    def loader_apply(action, name: nil, version: nil, folder: nil, online: false, consent: false)
      args = [name, version, folder].map { |s| s.nil? ? 0 : Types.key(s) }
      @api.lmx_loader_apply(Types.key(action), *args, online.equal?(true) ? 1 : 0, consent.equal?(true) ? 1 : 0)
    end

    def release(v)
      p = @live.delete(v)
      @api.lmx_release(p) if p
    end

    def view(v)
      p = [0].pack('J')
      size = [0].pack('J')
      check(@api.lmx_view(ref(v), p, size))
      n = size.unpack1('J')
      n.zero? ? ''.b : Fiddle::Pointer.new(p.unpack1('J'))[0, n]
    end

    def scalar(v, op)
      format = { lmx_kind: 'i!', lmx_count: 'J', lmx_as_long: 'l!', lmx_as_double: 'd' }.fetch(op)
      out = [0].pack(format)
      check(@api.public_send(op, ref(v), out))
      out.unpack1(format)
    end

    def write(v) = own(@api.lmx_write(ref(v)))
    def at(v, i) = own(@api.lmx_at(ref(v), Types.index(i)))
    def key(v, i) = own(@api.lmx_key(ref(v), Types.index(i)))
    def get(v, k) = own(@api.lmx_get(ref(v), Types.key(k)))
    def nth(v, k, i)
      k = Types.key(k)
      own(@api.lmx_nth(ref(v), k, k.bytesize, Types.index(i)))
    end
    def put_long(v, k, x) = check(@api.lmx_put_long(ref(v), Types.key(k), Types.long(x)))
    def put(v, k, x) = check(@api.lmx_put(ref(v), Types.key(k), ref(x)))
    def append(v, k, x) = check(@api.lmx_append(ref(v), k.nil? ? 0 : Types.key(k), ref(x)))
    def erase(v, i) = check(@api.lmx_erase(ref(v), Types.index(i)))
    def bind(v, name) = own(@api.lmx_bind(ref(v), Types.key(name)))
    def invoke(v, args, named)
      argv = args.map { |x| ref(x).to_i }.pack('J*')
      own(@api.lmx_invoke(ref(v), args.length, args.empty? ? 0 : argv, optional(named)))
    end

    private

    def pointer = @ptr || raise(IOError, 'Closed LMX context')
    def ref(v) = @live.fetch(v) { raise IOError, 'Released or foreign LMX value' }
    def optional(v) = v.nil? ? 0 : ref(v)
    def own(p)
      raise Error.new(status, error) if p.null?
      value = Value.new(self)
      @live[value] = p
      value
    end
    def check(rc)
      raise Error.new(rc, error) unless rc.zero?
    end
  end

  class Value
    def initialize(ctx)
      @ctx = ctx
    end
    def release = @ctx.release(self)
    def kind = @ctx.scalar(self, :lmx_kind)
    def count = @ctx.scalar(self, :lmx_count)
    def as_long = @ctx.scalar(self, :lmx_as_long)
    def as_double = @ctx.scalar(self, :lmx_as_double)
    def view = @ctx.view(self)
    def write = @ctx.write(self)
    def dumps
      text = write
      begin
        text.view.force_encoding(Encoding::UTF_8)
      ensure
        text.release
      end
    end

    def at(i) = @ctx.at(self, i)
    def key(i) = @ctx.key(self, i)
    def get(k) = @ctx.get(self, k)
    def nth(k, i) = @ctx.nth(self, k, i)
    def put_long(k, x) = @ctx.put_long(self, k, x)
    def put(k, x) = @ctx.put(self, k, x)
    def append(k, x) = @ctx.append(self, k, x)
    def erase(i) = @ctx.erase(self, i)
    def bind(name) = @ctx.bind(self, name)
    def invoke(args = [], named = nil) = @ctx.invoke(self, args, named)
  end
end
