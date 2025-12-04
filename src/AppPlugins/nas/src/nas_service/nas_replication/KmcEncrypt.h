/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* Description: kmc encrypt and decrypt method used by saving remote device user passwd
* Author: l00347293
* Create: 2022-03-26
*/

#ifndef KMC_ENCRYPT_H
#define KMC_ENCRYPT_H

#include <string>

class KmcEncrypt {
public:
    static int Encrypt(const std::string &plainText, std::string &cipherText);
    static int Decrypt(std::string &plainText, const std::string &cipherText);
};

#endif