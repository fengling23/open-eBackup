/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file FusionStorageRestApiError.h
 * @author WX1252978
 * @brief FusionStorageRestApiError.h
 * @version 0.1
 * @date 2023-05-23
 */
#ifndef FUSIONSTORAGE_RESTAPI_ERRORCODE_H
#define FUSIONSTORAGE_RESTAPI_ERRORCODE_H

#include <string>

enum class FusionStorageRestApiErrorCode {
    // 正常状态
    RESTAPI_OK = 0,
    // 错误的API请求参数
    RESTAPI_ERR_WRONG_REQUEST_PARAMETER = 1577209949,
    // 登录target失败
    RESTAPI_ERR_LOGIN_TARGET_FAILED = 1577209948,
    // 获得WWN失败
    RESTAPI_ERR_GET_WWN_FAILED = 1577210079,
    // 建立host-lun映射失败
    RESTAPI_ERR_CREATE_MAPPING_FAILED = 1577210093,
    // 获得磁盘路径
    RESTAPI_ERR_GET_DISKPATH_FAILED = 1577210104,
    // 启动器不存在
    RESTAPI_ERR_INITIATOR_IS_NOT_EXIST = 1577213518,

    RESTAPI_ERR_UNKNOWN = 0x7FFFFFFF
};

#endif