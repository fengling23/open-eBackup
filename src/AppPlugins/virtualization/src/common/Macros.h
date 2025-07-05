/* *
 * Copyright (c) Huawei Technologies Co., Ltd. 2019-2019. All rights reserved.
 *
 * @file Macros.h
 * @brief
 * @version 0.1
 * @date 2020-06-03
 *
 */
#ifndef VIRT_PLUGIN_MACRO_H
#define VIRT_PLUGIN_MACRO_H

#ifndef WIN32
#include <Python.h>
#endif

#define VIRT_PLUGIN_EXPORT  __declspec(dllexport)

#define VIRT_PLUGIN_NAMESPACE_BEGIN namespace VirtPlugin {
#define VIRT_PLUGIN_NAMESPACE_END }
#define USING_NAMESPACE_VIRT_PLUGIN using namespace VirtPlugin

#ifndef WIN32
#define  PY_INTIALIZE if (!Py_IsInitialized()) { \
        Py_Initialize(); \
        }
#define PY_DECONSTRUCT if (m_objectMap.empty() && Py_IsInitialized()) { \
        Py_Finalize(); \
    }
#endif

#endif  // _VIRT_PLUGIN_MACRO_H_
