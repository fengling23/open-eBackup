# 递归添加 aio 所有cpp文件
file(GLOB_RECURSE nas_index_srcs *.cpp)

add_library(nas_index_obj
    OBJECT
    ${nas_index_srcs}
)

target_include_directories(nas_index_obj
    PRIVATE
    ${NAS_SERVICE_ROOT_DIR}
    ${NAS_ROOT_PATH}/src
    ${NAS_ROOT_PATH}/src/common
    ${NAS_ROOT_PATH}/src/common/constant
    ${NAS_ROOT_PATH}/src/utils
    ${NAS_SERVICE_ROOT_DIR}
    ${PLUGIN_FRAMEWORK_PATH}/inc
    ${PLUGIN_FRAMEWORK_PATH}/inc/thrift_interface
    ${PLUGIN_FRAMEWORK_PATH}/inc/rpc
    ${PLUGIN_FRAMEWORK_PATH}/inc/common
    ${PLUGIN_FRAMEWORK_PATH}/inc/job
    ${PLUGIN_FRAMEWORK_PATH}/inc/job_mgr
    ${PLUGIN_FRAMEWORK_PATH}/inc/rpc/certificateservice
    ${PLUGIN_FRAMEWORK_PATH}/inc/client
    ${PLUGIN_SCANNER_PATH}/src/interface
    ${MODULE_ROOT_PATH}/src/
    ${MODULE_ROOT_PATH}/src/parser
#    ${DME_PATH}/Framework/src/inc
)

target_link_libraries(nas_index_obj
    PRIVATE
    nas_share_common_obj
)
