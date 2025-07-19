add_library(volume_fusionstorage_client_obj
    OBJECT
    FusionStorageClient.cpp
    GetFusionStorageRequest.cpp
    FusionStorageRestClient.cpp
    FusionStorageRestApiRequest.cpp
)
 
target_include_directories(volume_fusionstorage_client_obj
    PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}
    ${CMAKE_CURRENT_SOURCE_DIR}/../../../
)

target_link_libraries(volume_fusionstorage_client_obj
        PRIVATE
        vir_safe_cmplib
        )
