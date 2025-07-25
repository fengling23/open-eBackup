file(GLOB_RECURSE apsara_stack_srcs *.cpp *.h)
add_library(apsara_stack_engine
        SHARED
        ${apsara_stack_srcs})

target_link_libraries(apsara_stack_engine
    PUBLIC
    vir_safe_cmplib
)