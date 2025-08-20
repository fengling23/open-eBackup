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

import subprocess
import os
from common.common import output_result_file
from common.const import ExecuteResultEnum, SubJobStatusEnum
from common.common_models import ActionResult
from demo.demodb.common.log import log
from demo.demodb.handle.backup.demodb_backup_service import DemoDBBackupService
from common.common_models import ActionResult, SubJobDetails
from common.const import ExecuteResultEnum, CMDResult, SubJobStatusEnum
from common.common_models import SubJobDetails, LogDetail
from common.util.exec_utils import exec_overwrite_file

class BackupAbility:

    def __init__(self):
        pass

    @staticmethod
    def allow_backup_in_local_node(req_id, job_id, sub_id, json):
        return DemoDBBackupService.allow_backup_in_local_node(req_id, job_id, sub_id)

    @staticmethod
    def allow_backup_sub_job_in_local_node(req_id, job_id, sub_id, json):
        log.info(
            f'start allow_backup_sub_job_in_local_node, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.allow_backup_in_local_node(req_id, job_id, sub_id)

    @staticmethod
    def query_backup_copy(req_id, job_id, sub_id, json):
        log.info(
            f'start query_backup_copy, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.query_backup_copy(req_id, job_id, sub_id)

    @staticmethod
    def check_backup_job_type(req_id, job_id, sub_id, json):
        log.info(
            f'start check_backup_job_type, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.check_backup_job_type(req_id, job_id, sub_id, json)

    @staticmethod
    def backup_prerequisite(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_prerequisite, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_pre_job(req_id, job_id, sub_id, json)

    @staticmethod
    def backup_prerequisite_progress(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_prerequisite_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_prerequisite_progress(req_id, job_id, sub_id, json)

    @staticmethod
    def backup_gen_sub_job(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_gen_sub_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_gen_sub_job(req_id, job_id, sub_id, json)

    @staticmethod
    def backup(req_id, job_id, sub_id, json):
        log.info(
            f'start backup, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        output_result_file(req_id, output.dict(by_alias=True))
        def get_install_head_path():
            """ 
            功能描述: 通过环境变量获取agent安装目录
            参数：无
            linux路径: /opt/DataBackup/ProtectClient/ProtectClient-E/log/Plugins/GeneralDBPlugin  
            windows路径:C:\DataBackup\ProtectClient\ProtectClient-E\log\Plugins\GeneralDBPlugin
            默认返回值: 1.Linux:/opt  2.Windows: C:
            """
            return os.getenv("DATA_BACKUP_AGENT_HOME")

        sub_dict = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, taskStatus=SubJobStatusEnum.COMPLETED.value)
        env_path = get_install_head_path()
        interface_name = "ReportJobDetails"
        PARAM_FILE_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/tmp"
        RESULT_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/stmp"
        INPUT_FILE_PREFFIX = "rpcInput"
        OUTPUT_FILE_PREFFIX = "rpcOutput"
        input_file_path = os.path.join(PARAM_FILE_PATH, INPUT_FILE_PREFFIX + str(req_id))
        output_file_path = os.path.join(RESULT_PATH, OUTPUT_FILE_PREFFIX + str(req_id))
        RPC_TOOL = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/bin/rpctool.sh"
        exec_overwrite_file(input_file_path, sub_dict.dict(by_alias=True))
        cmd = f"sh {RPC_TOOL} {interface_name} {input_file_path} {output_file_path}"
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True
        )

        return ExecuteResultEnum.SUCCESS

    @staticmethod
    def backup_post_job(req_id, job_id, sub_id, json):
        log.info(
            f'start execute backup_post_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        output_result_file(req_id, output.dict(by_alias=True))
        def get_install_head_path():
            """ 
            功能描述: 通过环境变量获取agent安装目录
            参数：无
            linux路径: /opt/DataBackup/ProtectClient/ProtectClient-E/log/Plugins/GeneralDBPlugin  
            windows路径:C:\DataBackup\ProtectClient\ProtectClient-E\log\Plugins\GeneralDBPlugin
            默认返回值: 1.Linux:/opt  2.Windows: C:
            """
            return os.getenv("DATA_BACKUP_AGENT_HOME")

        sub_dict = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, taskStatus=SubJobStatusEnum.COMPLETED.value)
        env_path = get_install_head_path()
        interface_name = "ReportJobDetails"
        PARAM_FILE_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/tmp"
        RESULT_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/stmp"
        INPUT_FILE_PREFFIX = "rpcInput"
        OUTPUT_FILE_PREFFIX = "rpcOutput"
        input_file_path = os.path.join(PARAM_FILE_PATH, INPUT_FILE_PREFFIX + str(req_id))
        output_file_path = os.path.join(RESULT_PATH, OUTPUT_FILE_PREFFIX + str(req_id))
        RPC_TOOL = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/bin/rpctool.sh"
        exec_overwrite_file(input_file_path, sub_dict.dict(by_alias=True))
        cmd = f"sh {RPC_TOOL} {interface_name} {input_file_path} {output_file_path}"
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True
        )

        return ExecuteResultEnum.SUCCESS

    @staticmethod
    def backup_post_job_progress(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_prerequisite_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_post_job_progress(req_id, job_id, sub_id, json)
