file(GLOB_RECURSE sqlserver_obj_srcs *.cpp)
add_library(sqlserver_obj
    OBJECT
    ${sqlserver_obj_srcs}
)

target_include_directories(sqlserver_obj
    PRIVATE
    ${CMAKE_CURRENT_SOURCE_DIR}/../../common
)

target_link_libraries(sqlserver_obj
    PRIVATE
    safe_cmplib
)