file(GLOB_RECURSE hcs_srcs *.cpp *.h)
add_library(hcs_engine
        SHARED
        ${hcs_srcs})

target_link_libraries(hcs_engine
    PUBLIC
    vir_safe_cmplib
)