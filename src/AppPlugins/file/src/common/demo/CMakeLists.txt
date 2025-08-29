MESSAGE(STATUS "Current path: ${CMAKE_CURRENT_SOURCE_DIR}")
add_definitions(-fPIC)
add_library(demo_obj
    OBJECT
    ${CMAKE_CURRENT_SOURCE_DIR}/DemoCommonService.cpp
)

set_target_properties(demo_obj PROPERTIES POSITION_INDEPENDENT_CODE ON)

message( ${PLUGIN_SCANNER_PATH})
SET(PLUGIN_BACKUP_PATH ${CMAKE_CURRENT_SOURCE_DIR}/../../../../../FS_Backup)
message(STATUS "PLUGIN_BACKUP_PATH = ${PLUGIN_BACKUP_PATH}")

target_include_directories(demo_obj
    PUBLIC
    #Module open third-party included path
    ${OPEN_SRC_PATH}/boost_rel/include
    ${OPEN_SRC_PATH}/jsoncpp_rel/include
    ${OPEN_SRC_PATH}/thrift_rel/include
    ${PLUGIN_FRAMEWORK_PATH}/inc
    ${PLUGIN_FRAMEWORK_PATH}/inc/client
    ${PLUGIN_FRAMEWORK_PATH}/inc/common
    ${PLUGIN_FRAMEWORK_PATH}/inc/job
    ${PLUGIN_FRAMEWORK_PATH}/inc/job_mgr
    ${PLUGIN_FRAMEWORK_PATH}/inc/rpc
    ${PLUGIN_FRAMEWORK_PATH}/inc/rpc/certificateservice
    ${PLUGIN_FRAMEWORK_PATH}/inc/rpc/servicefactory
    ${PLUGIN_FRAMEWORK_PATH}/inc/rpc/thriftservice
    ${PLUGIN_FRAMEWORK_PATH}/inc/thrift_interface
    ${PLUGIN_MODULE_PATH}/third_open_src/thrift_rel/include
    ${PLUGIN_MODULE_PATH}/third_open_src/boost_rel/include
    ${PLUGIN_MODULE_PATH}/src
    ${PLUGIN_MODULE_PATH}/src/libsmb_ctx
    ${PLUGIN_SRC_PATH}
    ${PLUGIN_SRC_PATH}/common
    ${PLUGIN_SRC_PATH}/common/constant
    ${PLUGIN_SRC_PATH}/component/statistics
    ${PLUGIN_SRC_PATH}/component
    ${PLUGIN_BACKUP_PATH}/src
    ${PLUGIN_BACKUP_PATH}/src/model
    ${PLUGIN_BACKUP_PATH}/src/service
    ${PLUGIN_BACKUP_PATH}/src/common
    ${MODULE_ROOT_PATH}/src
    ${MODULE_ROOT_PATH}/src/parser
    ${MODULE_ROOT_PATH}/src/metafile_parser
    ${MODULE_ROOT_PATH}/src/common
    ${MODULE_ROOT_PATH}/src/libnfs_ctx
    ${MODULE_ROOT_PATH}/src/threadpool
    ${MODULE_ROOT_PATH}/src/libsmb_ctx


    #Module src included path
    ${MODULE_ROOT_PATH}/src
    ${MODULE_ROOT_PATH}/src/common
    ${MODULE_ROOT_PATH}/src/log
    ${MODULE_ROOT_PATH}/src/parser
    ${MODULE_ROOT_PATH}/src/system
    ${MODULE_ROOT_PATH}/src/threadpool
    ${MODULE_ROOT_PATH}/src/define
    ${MODULE_ROOT_PATH}/src/security
    ${FRAMEWORK_PLATFORM_PATH}/SecureCLib_rel/include

    ${PLUGIN_ROOT_PATH}
    ${OPENSRC_THRIFT_INC_PATH}
    ${OPEN_SRC_PATH}/boost_rel/include
    ${MODULE_PLATFORM_PATH}/SecureCLib_rel/include
    ${OPEN_SRC_PATH}/jsoncpp_rel/include
    ${PLUGIN_SCANNER_PATH}/include
    ${PLUGIN_SCANNER_PATH}/include/common
    ${PLUGIN_SCANNER_PATH}/include/checkpoint
    ${PLUGIN_SCANNER_PATH}/include/filter
    ${PLUGIN_SCANNER_PATH}/include/interface
    ${PLUGIN_SCANNER_PATH}/include/model
    ${PLUGIN_SCANNER_PATH}/include/service
    ${PLUGIN_SCANNER_PATH}/include/statistics
    ${PLUGIN_SCANNER_PATH}/include/utils
)

target_link_libraries(demo_obj
    PRIVATE
    scanner_interface
    basic_job
    common_dep
)