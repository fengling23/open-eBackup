file(GLOB_RECURSE oceanstor_srcs *.cpp)
add_library(oceanstor_obj
    SHARED
    ${oceanstor_srcs})

target_link_libraries(oceanstor_obj
        PRIVATE
        vir_safe_cmplib
        )