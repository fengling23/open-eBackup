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

from common.common_models import LogDetail
from exchange.commons.const import BodyErr


class ExchangeErrCodeException(Exception):
    """
    Note：用于函数任务信息日志提示
        label: 提示信息label
        log_param： label对应的翻译信息
            example： "plugin_restore_subjob_success_label": "子任务（{0}）恢复成功，共恢复文件数量：{1}，共恢复数据量：{2}。",
        log_level: 日志等级
    """

    def __init__(self, log_detail: LogDetail):
        super().__init__()
        self._log_detail = log_detail

    def get_log_detail(self):
        return self._log_detail


class ExchangeInternalException(Exception):
    """
    exchange内部异常
    """

    def __init__(self, message: str, code=BodyErr.ERROR_INTERNAL.value, param=None):
        super().__init__()
        if param is None:
            param = []
        self.message = message
        self.code = code
        self.param = param
