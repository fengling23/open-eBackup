#
# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at
# http://mozilla.org/MPL/2.0/.
#
# Copyright (c) [2024] Huawei Technologies Co.,Ltd.
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
#

from db2.comm.const import Db2Const


def is_power_rhel_ha(resource_type):
    """
    判断指定资源类型是否为 POWERHA 或 RHELHA

    :param resource_type: 资源类型字符串
    :return: 如果为 Db2Const.POWERHA 或 Db2Const.RHELHA，返回 True；否则返回 False
    """
    return resource_type == Db2Const.POWERHA or resource_type == Db2Const.RHELHA
