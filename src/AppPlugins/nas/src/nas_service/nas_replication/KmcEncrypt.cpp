/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* Description: kmc encrypt and decrypt method used by saving remote device user passwd
* Author: l00347293
* Create: 2022-03-26
*/
#include "KmcEncrypt.h"
#include "kmcv3_src/kmcv3.h"
#include "log/Log.h"
#include "system/System.hpp"

namespace {
    const std::string CUR_MODULE_NAME = "NasKmcClient";
}

int KmcEncrypt::Encrypt(const std::string &plainText, std::string &cipherText)
{
    HCP_Log(DEBUG, CUR_MODULE_NAME) << "Enter Encrypt."  << HCPENDLOG;
    char *enPassWord = nullptr;
    if (EncryptV3c(KMC_DOMAIN::KMC_SHARE_INNER_DOMAIN, plainText.c_str(), &enPassWord) != KMC_RET::KMC_SUCESS) {
        HCP_Log(ERR, CUR_MODULE_NAME) << "Encrypt failed." << HCPENDLOG;
        return Module::FAILED;
    }
    if (enPassWord != nullptr) {
        cipherText = enPassWord;
        uint64_t len = cipherText.length();
        memset_s(enPassWord, len, 0, len);
    }
    if (cipherText.empty()) {
        HCP_Log(ERR, CUR_MODULE_NAME) << "CipherText is empty string." << HCPENDLOG;
        return Module::FAILED;
    }
    KmcFree(enPassWord);
    HCP_Log(DEBUG, CUR_MODULE_NAME) << "Finish Encrypt."  << HCPENDLOG;
    return Module::SUCCESS;
}

int KmcEncrypt::Decrypt(std::string &plainText, const std::string &cipherText)
{
    HCP_Log(DEBUG, CUR_MODULE_NAME) << "Enter Decrypt."  << HCPENDLOG;
    char *keyData = nullptr;
    if (DecryptV3c(KMC_DOMAIN::KMC_SHARE_INNER_DOMAIN, &keyData, cipherText.c_str()) != KMC_RET::KMC_SUCESS) {
        HCP_Log(ERR, CUR_MODULE_NAME) << "Decrypt failed." << HCPENDLOG;
        return Module::FAILED;
    }
    if (keyData != nullptr) {
        plainText = keyData;
        uint64_t len = plainText.length();
        memset_s(keyData, len, 0, len);
    }
    if (plainText.empty()) {
        HCP_Log(ERR, CUR_MODULE_NAME) << "PlainText is empty string." << HCPENDLOG;
        return Module::FAILED;
    }
    KmcFree(keyData);
    keyData = nullptr;
    HCP_Log(DEBUG, CUR_MODULE_NAME) << "Finish Decrypt."  << HCPENDLOG;
    return Module::SUCCESS;
}
