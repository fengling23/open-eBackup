/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
#ifndef OBS_PLUGIN_SERVICE_COMMON_H
#define OBS_PLUGIN_SERVICE_COMMON_H

namespace OBSPlugin {
    enum class AppType {
        APPTYPE_NONE,
        APPTYPE_OBJECT_STORAGE,
        APPTYPE_INDEX,
        APPTYPE_ARCHIVE,
    };
}

#endif
