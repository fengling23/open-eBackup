file(GLOB_RECURSE demo_srcs *.cpp *.h)
add_library(demo_volume_obj
        SHARED
        ${demo_srcs})

target_link_libraries(demo_volume_obj
    PUBLIC
    vir_safe_cmplib
)
