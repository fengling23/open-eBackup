/* *
 * Copyright (c) Huawei Technologies Co., Ltd. 2019-2019. All rights reserved.
 *
 * @file ApiOperatorManager.h
 * @brief
 * @version 0.1
 * @date 2020-06-03
 *
 */
#ifndef API_OPERATOR_MANAGER_H
#define API_OPERATOR_MANAGER_H
#include <map>
#include <set>
#include <memory>
#include <mutex>
#include "common/Macros.h"
#include "ApiOperator.h"
#include "volume_handlers/common/ControlDevice.h"

namespace VirtPlugin {
class ApiOperatorManager {
public:
    static ApiOperatorManager *GetInstance();

    virtual int32_t GetRestApiOperator(const ControlDeviceInfo &info, std::shared_ptr <ApiOperator> &spRestApi,
                                       bool isGetFromCache = true, bool isOpService = false);

    void GetLevelAndRoleID(const std::string& mode, std::string& level, std::string& roleId) const;
private:
    ApiOperatorManager();
    virtual ~ApiOperatorManager();
    void InitStorageModel();
private:
    std::set<std::string> m_oceanStorageModel;
    std::set<std::string> m_doradoStorageModel;
    std::map<std::string, std::shared_ptr<ApiOperator>> m_mapApiOperator {};
    std::mutex m_Mutext;
};
}
#endif  // STORAGE_DISK_LIB_H
