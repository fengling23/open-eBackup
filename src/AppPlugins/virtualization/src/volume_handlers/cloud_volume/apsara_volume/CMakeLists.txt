file(GLOB_RECURSE apsara_volume *.cpp *.h)
add_library(apsara_volume_handler
    SHARED
    ${apsara_volume})

target_link_libraries(apsara_volume_handler
        PRIVATE
        vir_safe_cmplib
        )