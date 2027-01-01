# Argument passed directly to make; no shell expansion of its $(...) expression.
set(_args -j2)
if(SKIPLIST)
  # Keep APR's build/apr_rules.mk flags. Only upstream apr_skiplist.c uses
  # POSIX function-pointer casts which cannot pass ISO C99 -pedantic-errors.
  list(APPEND _args "ALL_CFLAGS=$(EXTRA_CFLAGS) $(NOTEST_CFLAGS) $(if $(filter tables/apr_skiplist.lo,$@),$(filter-out -pedantic-errors,$(CFLAGS)) -Wpedantic,$(CFLAGS))")
else()
  list(APPEND _args "OBJECTS=$(filter-out tables/apr_skiplist.lo,$(OBJECTS_unix))")
endif()
if(MODE STREQUAL "install")
  list(APPEND _args install)
endif()
execute_process(COMMAND "${MAKE}" ${_args} RESULT_VARIABLE result)
if(NOT result EQUAL 0)
  message(FATAL_ERROR "APR make ${MODE} failed: ${result}")
endif()
