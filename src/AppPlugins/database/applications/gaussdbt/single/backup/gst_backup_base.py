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

from abc import ABCMeta, abstractmethod

from common.common_models import ActionResult, SubJobDetails
from common.const import SubJobStatusEnum
from common.number_const import NumberConst
from gaussdbt.single.comm.utils.gst_single_comm_utils import GstSingleCommonUtil


class GstBackupBase(metaclass=ABCMeta):
    """GaussDB T备份任务执行基类
    """
    def __init__(self, task_name, pid, job_id, sub_job_id, param_dict):
        self.task_name = task_name
        self.pid = pid
        self.job_id = job_id
        self.sub_job_id = sub_job_id
        self.param_dict = param_dict
        self.sub_job_detail = SubJobDetails(
            taskId=self.job_id, subTaskId=self.sub_job_id, progress=NumberConst.ONE,
            logDetail=list(), taskStatus=SubJobStatusEnum.RUNNING.value)

    @abstractmethod
    def allow_backup_in_local_node(self):
        """是否允许本地运行备份任务"""
        pass

    @abstractmethod
    def check_backup_job_type(self):
        """检查备份任务类型"""
        pass

    @abstractmethod
    def query_job_permission(self):
        """查询应用权限信息"""
        pass

    @abstractmethod
    def exec_backup_pre_job(self):
        """备份前置"""
        pass

    @abstractmethod
    def gen_sub_job(self):
        """备份生成子任务"""
        pass

    @abstractmethod
    def exec_backup(self):
        """备份任务"""
        pass

    @abstractmethod
    def exec_backup_post_job(self):
        """备份后置"""
        pass

    @abstractmethod
    def abort_job(self):
        """中止任务"""
        pass

    @abstractmethod
    def output_action_result(self, action_ret: ActionResult):
        """输出任务结果到结果文件"""
        GstSingleCommonUtil.output_action_result(
            self.pid, action_ret.code, body_err=action_ret.body_err, body_err_params=action_ret.body_err_params,
            message=action_ret.message
        )
