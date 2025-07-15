add_library(agent_platform
    INTERFACE
    IMPORTED
    GLOBAL)

if(NOT WIN32)
    target_include_directories(agent_platform
        INTERFACE
        ${CMAKE_CURRENT_SOURCE_DIR}/../obj/libsecurec/include
        ${CMAKE_CURRENT_SOURCE_DIR}/KMCV3_rel/
        ${CMAKE_CURRENT_SOURCE_DIR}/KMCV3_rel/include/
        ${CMAKE_CURRENT_SOURCE_DIR}/KMCV3_rel/common/
        ${CMAKE_CURRENT_SOURCE_DIR}/KMCV3_rel/lib/
        ${CMAKE_CURRENT_SOURCE_DIR}/KMCV3_rel/sdp/
        ${CMAKE_CURRENT_SOURCE_DIR}/KMCV3_rel/cac/
    )

    target_link_directories(agent_platform
        INTERFACE
        ${CMAKE_CURRENT_SOURCE_DIR}/../obj/libsecurec/lib
        ${CMAKE_CURRENT_SOURCE_DIR}/KMCV3_rel/lib/
    )
endif()
