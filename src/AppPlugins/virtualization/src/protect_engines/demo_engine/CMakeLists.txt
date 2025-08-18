file(GLOB_RECURSE demo_srcs *.cpp *.h)
add_library(demo_engine
        SHARED
        ${demo_srcs})

target_link_libraries(demo_engine
    PUBLIC
    vir_safe_cmplib
)