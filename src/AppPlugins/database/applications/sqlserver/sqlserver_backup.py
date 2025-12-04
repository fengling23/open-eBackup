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

import os
import sys

from sqlserver.commons.common import output_action_result, check_del_dir_or_file
from sqlserver.commons.const import BodyErr, SQLServerCode, SQLServerType, ParamConstant
from sqlserver.commons.const import log
from sqlserver.sqlserver_always_on_backup import SQLServerBackupAlwaysOn
from sqlserver.sqlserver_backup_log import SQLServerBackupInstance
from sqlserver.sqlserver_base import SQLServerBase
from sqlserver.sqlserver_database_backup import SQLServerBackupDatabase
from common.cleaner import clear
from common.const import SysData
from common.parse_parafile import ParamFileUtil


class SQLServerBackupComm(object):

    def __init__(self, pid):
        self._sqlserver_object = None
        self._database_type = ""
        self.pid = pid

    @staticmethod
    def get_code(input_ret):
        if input_ret:
            tmp_code = SQLServerCode.SUCCESS.value
        else:
            tmp_code = SQLServerCode.FAILED.value
        return tmp_code

    @staticmethod
    def format_body_err(input_ret):
        tmp_body_err = 0
        if not input_ret:
            tmp_body_err = BodyErr.ERR_PLUGIN_CANNOT_BACKUP.value
        return tmp_body_err

    def create_sqlserver_backuper_by_backup_type(self, tmp_job_id, tmp_sub_job_id):
        file_path = os.path.join(ParamConstant.PARAM_FILE_PATH, f"param{self.pid}")
        try:
            json_param = SQLServerBase.read_temp_file(file_path)
        except Exception as e:
            log.error(f"Read param file failed, err mgs is:{str(e)}")
            return False
        finally:
            check_del_dir_or_file(file_path)
        self._database_type = ParamFileUtil.parse_database_type(json_param)
        if self._database_type == SQLServerType.SQL_SERVER_DATABASE:
            self._sqlserver_object = SQLServerBackupDatabase(self.pid, tmp_job_id, tmp_sub_job_id, json_param)
        elif self._database_type == SQLServerType.SQL_SERVER_ALWAYS_ON:
            self._sqlserver_object = SQLServerBackupAlwaysOn(self.pid, tmp_job_id, tmp_sub_job_id, json_param)
        elif self._database_type in (SQLServerType.SQL_SERVER_INSTANCE, SQLServerType.SQL_SERVER_CLUSTER_INSTANCE):
            self._sqlserver_object = SQLServerBackupInstance(self.pid, tmp_job_id, tmp_sub_job_id, json_param)
        else:
            return False
        return True

    def allow_backup_in_local_node(self):
        tmp_ret = self._sqlserver_object.check_allow_backup_in_local()
        if tmp_ret:
            output_action_result(self.pid, self.get_code(tmp_ret), self.format_body_err(tmp_ret), "")
        return True

    def check_backup_job_type(self):
        tmp_code, tmp_body_err, tmp_message = self._sqlserver_object.check_backup_job_type()
        output_action_result(self.pid, tmp_code, tmp_body_err, tmp_message)
        return True

    def backup_prerequisite(self):
        tmp_ret = self._sqlserver_object.exec_pre_job()
        output_action_result(self.pid, self.get_code(tmp_ret), self.format_body_err(tmp_ret), "")
        return True

    def backup(self):
        tmp_ret = self._sqlserver_object.exec_sub_job()
        output_action_result(self.pid, self.get_code(tmp_ret), self.format_body_err(tmp_ret), "")
        return tmp_ret

    def backup_post_job(self):
        tmp_ret = self._sqlserver_object.exec_rear_job()
        output_action_result(self.pid, self.get_code(tmp_ret), self.format_body_err(tmp_ret), "")
        return True

    def query_backup_copy(self):
        tmp_ret = self._sqlserver_object.query_copy_info()
        if not tmp_ret:
            output_action_result(self.pid, self.get_code(tmp_ret), self.format_body_err(tmp_ret), "")
            return False
        return True

    def report_progress_comm(self):
        return self._sqlserver_object.report_progress_comm()

    def abort_job(self):
        return self._sqlserver_object.abort_job()

    def query_scan_repositories(self):
        return self._sqlserver_object.query_scan_repositories()


def func_exec(func_array, pid, job_id):
    try:
        ret = func_array[0]()
        return ret
    except Exception as exception:
        log.error(f"Exec cmd failed as exception: {str(exception)} pid: {pid} jobId: {job_id}")
    finally:
        clear(SysData.SYS_STDIN)
    return False


def do_work(args_list):
    cmd = args_list[0]
    pid = args_list[1]
    job_id = ""
    sub_job_id = ""
    if len(args_list) >= 3:
        job_id = args_list[2]
    if len(args_list) == 4:
        sub_job_id = args_list[3]
    backup_comm_inst = SQLServerBackupComm(pid)
    if not backup_comm_inst.create_sqlserver_backuper_by_backup_type(job_id, sub_job_id):
        output_action_result(pid, SQLServerCode.FAILED.value, BodyErr.ERROR_COMMON_INVALID_PARAMETER.value,
                             f"Cmd Param error")
        return False
    log.info(f"cmd:{cmd}")
    cmd_dict = {
        "CheckBackupJobType": [backup_comm_inst.check_backup_job_type],
        "AllowBackupInLocalNode": [backup_comm_inst.allow_backup_in_local_node],
        "BackupPrerequisite": [backup_comm_inst.backup_prerequisite],
        "Backup": [backup_comm_inst.backup],
        "BackupPostJob": [backup_comm_inst.backup_post_job],
        "QueryBackupCopy": [backup_comm_inst.query_backup_copy],
        "progress_comm": [backup_comm_inst.report_progress_comm],
        "AbortJob": [backup_comm_inst.abort_job],
        "QueryScanRepositories": [backup_comm_inst.query_scan_repositories]
    }
    func_array = cmd_dict.get(cmd)
    log.info(f"func_array:{func_array}")
    if not func_array:
        output_action_result(pid, SQLServerCode.FAILED.value, BodyErr.ERROR_COMMON_INVALID_PARAMETER.value,
                             f"Cmd not found.")
        return False
    if cmd == "progress_comm":
        try:
            ret = func_array[0]()
            if not ret:
                raise Exception("Exec backup progress_comm failed, ret is false.")
            return ret
        finally:
            clear(SysData.SYS_STDIN)
    else:
        return func_exec(func_array, pid, job_id)


if __name__ == '__main__':
    for line in sys.stdin:
        SysData.SYS_STDIN = line
        break
    args = sys.argv[1:]
    log.info(f"Call backup script paramCnt:{len(args)} args:{args}")
    if len(args) < 2:
        log.error(f"Not enough parameters, args:{args}.")
        sys.exit(1)
    try:
        result = do_work(args)
        log.info(f"Exec do backup work finished, result: {result}, args:{args}.")
    except Exception as err:
        log.error(f"Exec do backup work failed as err: {str(err)}, args:{args}.")
        sys.exit(1)
    sys.exit(0)
