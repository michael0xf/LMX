program counter
  use lmx
  implicit none
  type(c_ptr) :: ctx, doc, field
  integer(c_long), target :: n
  character(kind=c_char, len=*), parameter :: text = 'count: 0' // c_new_line
  character(kind=c_char, len=len(text)), target :: input = text
  character(kind=c_char, len=6), target :: key = 'count' // c_null_char

  if (lmx_abi() /= LMX_ABI_1) error stop 1
  ctx = lmx_open(LMX_ABI_1)
  if (.not. c_associated(ctx)) error stop 2
  doc = lmx_read(ctx, c_loc(input(1:1)), len(input, kind=c_size_t))
  if (.not. c_associated(doc)) error stop 3
  field = lmx_get(doc, c_loc(key(1:1)))
  if (lmx_as_long(field, c_loc(n)) /= LMX_OK) error stop 4
  call lmx_release(field)
  if (lmx_put_long(doc, c_loc(key(1:1)), n + 1_c_long) /= LMX_OK) error stop 5
  field = lmx_get(doc, c_loc(key(1:1)))
  if (lmx_as_long(field, c_loc(n)) /= LMX_OK) error stop 6
  call lmx_release(field)
  call lmx_release(doc)
  if (lmx_close(ctx) /= LMX_OK .or. n /= 1_c_long) error stop 7
  print '(a,i0)', 'count: ', n
end program counter
