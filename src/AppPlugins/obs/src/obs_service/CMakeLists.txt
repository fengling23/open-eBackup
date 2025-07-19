set(OBS_SERVICE_ROOT_DIR ${CMAKE_CURRENT_SOURCE_DIR})
# 编译子目录
add_subdirectory(obs_resource)
add_subdirectory(obs_index)
add_subdirectory(obs_common)
add_subdirectory(obs_backup)
add_subdirectory(obs_restore)