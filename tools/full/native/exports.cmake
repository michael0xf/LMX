# These static targets are linked into the Full shared library. Enable the
# upstream public ABI annotations without exposing private implementation
# details, changing other users of the collection or compiling second copies.
if(TARGET bson_static)
    # BSON_COMPILATION plus the absence of BSON_STATIC activates BSON_API.
    # Leave the usage requirements for other static targets intact.
    get_target_property(_full_bson_defs bson_static COMPILE_DEFINITIONS)
    list(REMOVE_ITEM _full_bson_defs BSON_STATIC)
    set_property(TARGET bson_static PROPERTY COMPILE_DEFINITIONS "${_full_bson_defs}")
    unset(_full_bson_defs)
endif()
if(TARGET expat)
    target_compile_definitions(expat PRIVATE XML_ENABLE_VISIBILITY=1)
endif()
