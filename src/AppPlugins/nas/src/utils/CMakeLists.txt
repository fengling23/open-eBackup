# 递归添加nas_service目录下所有的cpp文件
file(GLOB_RECURSE utility_srcs *.cpp)

add_library(utility_obj
    OBJECT
    ${utility_srcs}
)

target_include_directories(utility_obj
    PRIVATE
    ${PLUGIN_FRAMEWORK_PATH}/inc/thrift_interface
    ${PLUGIN_FRAMEWORK_PATH}/inc
    ${MODULE_PLATFORM_PATH}/SecureCLib_rel/include
    ${OPEN_SRC_PATH}/jsoncpp_rel/include
    ${OPEN_SRC_PATH}/boost_rel/include
    ${OPEN_SRC_PATH}/tinyxml2_rel/include
    ${OPEN_SRC_PATH}/esdk_rel/include
    ${OPEN_SRC_PATH}/thrift_rel/include
    ${OPEN_SRC_PATH}/lnfs_rel/include
    ${PLUGIN_COMMON_PATH}/application
    ${PLUGIN_COMMON_PATH}/constant
    ${PLUGIN_SRC_PATH}
    ${PLUGIN_SRC_PATH}/common
    ${MODULE_ROOT_PATH}/src/
    ${MODULE_ROOT_PATH}/src/config_reader
    ${MODULE_ROOT_PATH}/src/threadpool
    ${MODULE_ROOT_PATH}/src/libnfs_ctx
)

