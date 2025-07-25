/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * Description: Manage statistics for backup and scan processes
 * Author: m00615939
 * Create: 2022-07-06
 */
#ifndef APPPLUGIN_FILE_SHARERESOURCEMANAGER_H
#define APPPLUGIN_FILE_SHARERESOURCEMANAGER_H
#include <memory>
#include <unordered_map>
#include <mutex>
#include <string>
#include <boost/filesystem.hpp>
#include "Semaphore.h"
#include "JsonFileTool.h"
#include "utils/PluginUtilities.h"

enum class ShareResourceType {
    NONE = -1,
    BACKUP = 0,
    SCAN = 1
};

class ShareResourceManager {
public:
    static ShareResourceManager& GetInstance();
    void SetResourcePath(const std::string &path, const std::string &jobId);
    void Wait(ShareResourceType resType, const std::string &jobId);
    void Signal(ShareResourceType resType, const std::string &jobId);
    bool DeleteResource(ShareResourceType resType, const std::string &jobId);
    /* 该函数仅用于删除在ShareResourceMap中保存的Semaphore和ResourcePath信息，不删除文件 */
    void RemoveResourceCache(ShareResourceType resType, const std::string &jobId);
    bool CanReportStatToPM(const std::string mainTaskId);
    template <class T>
    bool UpdateResource(ShareResourceType resType, const std::string& jobId, T& resourceInfo)
    {
        std::string fileName = GetFileName(resType, jobId);
        bool ret = JsonFileTool::WriteToFile(resourceInfo, fileName);
        return ret;
    }

    template <class T>
    bool InitResource(ShareResourceType resType, const std::string &jobId, T& resourceInfo)
    {
        std::string resourcePath = GetJobResourcePath(jobId);
        PluginUtils::CreateDirectory(resourcePath);
        std::string fileName = GetFileName(resType, jobId);
        Wait(resType, jobId);
        bool ret = JsonFileTool::WriteToFile(resourceInfo, fileName);
        Signal(resType, jobId);
        return ret;
    }

    template <class T>
    bool QueryResource(ShareResourceType resType, const std::string &jobId, T& resourceInfo)
    {
        std::string fileName = GetFileName(resType, jobId);
        if (!PluginUtils::IsFileExist(fileName)) {
            ERRLOG("QueryResource failed, file: [ %s ] doesn't exist", fileName.c_str());
            return false;
        }
        bool ret = JsonFileTool::ReadFromFile(fileName, resourceInfo);
        return ret;
    }

    template <class T>
    bool QueryResource(const std::string& fileName, T& resourceInfo)
    {
        if (!PluginUtils::IsFileExist(fileName)) {
            ERRLOG("QueryResource failed, file: [ %s ] doesn't exist", fileName.c_str());
            return false;
        }
        bool ret = JsonFileTool::ReadFromFile(fileName, resourceInfo);
        return ret;
    }
private:
    ShareResourceManager();
    ~ShareResourceManager();
    std::string GetFileName(ShareResourceType resType, const std::string &jobId);
    std::string CalculateKey(ShareResourceType resType, const std::string &jobId);
    std::shared_ptr<Semaphore> GetSemaphore(const std::string& key);
    void RemoveSemaphore(const std::string& key);
    std::string GetJobResourcePath(const std::string &jobId);
    void RemoveJobResourcePath(const std::string &jobId);
private:
    std::unordered_map<std::string, std::shared_ptr<Semaphore>> m_ResSemaphoreMap;
    std::mutex m_mutex;
    std::mutex m_taskMutex;
    std::mutex m_cachePathMutex;
    std::unordered_map<std::string, time_t> m_TaskReportMap; // mainJobId : lastReportTime
    std::unordered_map<std::string, std::string> m_jobCachePathMap; // JobId : ResourcePath
};

#endif // APPPLUGIN_FILE_SHARERESOURCEMANAGER_H