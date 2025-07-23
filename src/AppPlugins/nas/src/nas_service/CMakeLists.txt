set(NAS_SERVICE_ROOT_DIR ${CMAKE_CURRENT_SOURCE_DIR})
# 编译子目录
add_subdirectory(nas_share)
add_subdirectory(nas_index)
add_subdirectory(nas_livemount)
add_subdirectory(nas_snapshot)
add_subdirectory(nas_replication)
add_subdirectory(nas_archive)
add_subdirectory(nas_resource)