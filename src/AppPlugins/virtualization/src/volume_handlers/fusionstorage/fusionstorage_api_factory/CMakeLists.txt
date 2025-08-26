aux_source_directory(. FUSIONSTORAGEAPI_FACTORY_SRCS)

include_directories(
    ${CMAKE_CURRENT_SOURCE_DIR}/../
)

add_library(fusionstorageapi_factory_obj
    OBJECT
    ${FUSIONSTORAGEAPI_FACTORY_SRCS}
)

target_include_directories(fusionstorageapi_factory_obj
    PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}
)

target_link_libraries(fusionstorageapi_factory_obj
        PRIVATE
        vir_safe_cmplib
        )