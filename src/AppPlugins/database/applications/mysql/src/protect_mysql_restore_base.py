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
import time

from common.cleaner import clear
from common.common import execute_cmd
from common.const import RepositoryDataTypeEnum
from common.util.cmd_utils import cmd_format
from common.util.exec_utils import exec_overwrite_file
from common.util.kmc_utils import Kmc
from mysql import log
from mysql.src.common.constant import RestoreType, \
    MySQLJsonConstant, MySQLClusterType, RoleType, MySQLRestoreStep, MysqlExecSqlError, \
    SystemConstant, SystemServiceType, ExecCmdResult, MySQLStrConstant, MysqlPrivilege
from mysql.src.common.error_code import MySQLErrorCode
from mysql.src.common.execute_cmd import safe_get_environ, get_change_master_cmd, \
    get_cluster_type_from_target_env
from mysql.src.common.parse_parafile import ReadFile
from mysql.src.protect_mysql_base import MysqlBase
from mysql.src.service.restore.log_restore import LogRestore
from mysql.src.service.restore.restore_param import RestoreParam
from mysql.src.utils.common_func import exec_mysql_sql_cmd, SQLParam, get_version_from_sql, \
    find_log_bin_path_dir_from_cnf
from mysql.src.utils.mysql_utils import MysqlUtils
from mysql.src.utils.restore_func import parse_time_stamp, parse_xtrabackup_info, \
    convert_to_timestamp, convert_restore_binlog_files_str, get_bin_log_names, parse_log_meta, stop_slave, \
    reset_slave_all, start_slave, show_master_status


# coding=utf-8


class MysqlRestoreBase(MysqlBase):
    def __init__(self, p_id, job_id, sub_job_id, json_param):
        super().__init__(p_id, job_id, sub_job_id, json_param)
        self._restore_step = 0
        self._error_code = 0
        self._restore_time_stamp = json_param.get("job", {}).get("extendInfo", {}).get("restoreTimestamp", "")
        self.origin_log_path = os.path.dirname(self.get_mount_path(RepositoryDataTypeEnum.LOG_REPOSITORY.value))

    def pre_log_restore_param(self):
        try:
            connect_param_path = os.path.join(self._data_path, "connect_param.json")
            connect_param = ReadFile.read_param_file(connect_param_path)
        except Exception as exception_str:
            log.error(f"read connect param err:{exception_str}")
            connect_param = {}
        if connect_param:
            mysql_user = connect_param.get("user", self._mysql_user)
            encrypt_pwd = connect_param.get("passwd")
            try:
                mysql_passwd = Kmc().decrypt(encrypt_pwd)
            except Exception as err:
                log.warning(f"decrypt error,{err}")
                mysql_passwd = encrypt_pwd
        else:
            mysql_user = self._mysql_user
            mysql_passwd = safe_get_environ(self._mysql_pwd)
        return mysql_user, mysql_passwd

    def pre_log_restore(self, mysql_host, mysql_port, user, pass_str):
        max_allowed_packet = SystemConstant.MAX_ALLOWED_PACKET
        # 设置最大允许的数据包数量
        log.info(f"mysql_host {mysql_host}, mysql_port {mysql_port} user {user}")
        sql_param = SQLParam(mysql_host, mysql_port, user, pass_str)
        sql_param.sql = f"set global max_allowed_packet={max_allowed_packet};"
        ret, output = exec_mysql_sql_cmd(sql_param)
        # 设置最大等待超时时间
        log.info(f"ret:{ret},output:{output},{self.get_log_comm()}")
        sql_param.sql = f"set global wait_timeout=288000;"
        ret, output = exec_mysql_sql_cmd(sql_param)
        log.info(f"ret:{ret},output:{output},{self.get_log_comm()}")
        # 设置最大命令等待时间
        sql_param.sql = f"set global interactive_timeout=288000;"
        ret, output = exec_mysql_sql_cmd(sql_param)
        log.info(f"ret:{ret},output:{output},{self.get_log_comm()}")

    def log_restore(self, full_copy_path, restore_type, database_name=''):
        if self._restore_step >= MySQLRestoreStep.LOG_RESTORE:
            log.debug(f"Step {MySQLRestoreStep.LOG_RESTORE} has done. pid:{self._p_id} jobId:{self._job_id}")
            return True
        if restore_type == RestoreType.PXC_DB_COMMON_NODE:
            log.info(f"Get restore_type in step log restore: {restore_type} equal PXC DB COMMON NODE")
            self.write_restore_step_info(MySQLRestoreStep.LOG_RESTORE)
            return True

        try:
            with RestoreParam(self._p_id, self._json_param, self._job_id) as restore_param:
                restore_param.reset_sql_param()
                log_restore = LogRestore(self._job_id, self._sub_job_id, restore_param)
                log_restore.exec_restore()
                log.info(f"restore log success,{self.get_log_comm()}")
                return True
        except Exception as exception_str:
            log.error(f"log restore error,{exception_str}")
            return False

    def start_slave(self, channel=''):
        cmd = "start slave"
        if channel:
            cmd = cmd + cmd_format(" for channel '{}'", channel)
        try:
            sql_param = self.generate_sql_param()
            sql_param.sql = cmd
            ret, output = exec_mysql_sql_cmd(sql_param)
        except Exception as exception_str:
            output = str(exception_str)
            ret = False
        if not ret:
            if MysqlExecSqlError.ERROR_ACCESS_DENINED in output:
                self._error_code = MySQLErrorCode.RESTORE_CHECK_USER_FAILED
            log.error(f"Exec failed, sql:start slave. ret:{ret} pid:{self._p_id} jobId{self._job_id}")
            return False
        return True

    def exec_stop_slave(self, channel=''):
        cmd = "stop slave"
        if channel:
            cmd = cmd + cmd_format(" for channel '{}'", channel)
        try:
            sql_param = self.generate_sql_param()
            sql_param.sql = cmd
            ret, output = exec_mysql_sql_cmd(sql_param)
        except Exception as exception_str:
            output = str(exception_str)
            log.info(f"exec_stop_slave error:{exception_str}")
            ret = False
        if not ret:
            if MysqlExecSqlError.ERROR_ACCESS_DENINED in output:
                self._error_code = MySQLErrorCode.RESTORE_CHECK_USER_FAILED
            log.error(f"Exec_sql failed. sql:stop slave ret:%s, output:%s pid:%s jobId:%s",
                      ret, output, self._p_id, self._job_id)
            return False
        return True

    def restart_cluster(self, restore_type):
        ret, service_name = self.get_mysql_service_name()
        if not ret:
            log.error(f"Get mysql service name failed. pid:{self._p_id} jobId:{self._job_id}")
            return False
        ret, system_service_type = self.get_mysql_system_service_type()
        if self._restore_step >= MySQLRestoreStep.RESTART:
            log.debug(f"Step {MySQLRestoreStep.RESTART} has done. pid:{self._p_id} jobId:{self._job_id}")
            return True
        if restore_type in [RestoreType.PXC_INSTANCE_CLUSTER_NODE, RestoreType.PXC_DB_CLUSTER_NODE]:
            log.info(f"Get restore_type: {restore_type} equal PXC INSTANCE CLUSTER NODE")
            if system_service_type == SystemServiceType.SYSTEMCTL:
                cmd_str = f"systemctl start {MySQLStrConstant.MYSQLPXCSERVICES}"
            else:
                cmd_str = f"service {MySQLStrConstant.MYSQLPXCSERVICES} start"
        elif system_service_type == "manual":
            _, my_cnf_path = self.find_mycnf_path(self.my_cnf_path)
            user_name = MysqlUtils.get_data_path_user_name(my_cnf_path)
            cmd_str = f"mysqld --defaults-file={my_cnf_path} --user={user_name} --port={self._mysql_port} &"
        else:
            if system_service_type == SystemServiceType.SYSTEMCTL:
                cmd_str = f"systemctl restart {service_name}"
            else:
                cmd_str = f"service {service_name} restart"
        log.info(f"cmd_str:{cmd_str} begin, pid:{self._p_id} jobId:{self._job_id}")
        # execute_cmd 在linux red hat 8.7及以上执行命令存在阻塞问题。
        ret = os.system(f"{cmd_str} 2>&1 > /dev/null")
        log.info(f"cmd_str:{cmd_str} end,ret:{ret},pid:{self._p_id} jobId:{self._job_id}")
        if str(ret) != ExecCmdResult.SUCCESS:
            log.error(f"Exec systemctl restart mysql failed.")
            return False
        log.info(f"Start {service_name} success.")
        self.write_restore_step_info(MySQLRestoreStep.RESTART)
        return True

    def read_master_status_info(self):
        """
        从cache仓读取主节点的master status信息
        :return:
        """
        self.set_cache_path()
        if not self._cache_path:
            return False, {}
        copy_info_path = os.path.join(self._cache_path, "master_info.json")
        json_dict = ReadFile.read_param_file(copy_info_path)
        if not json_dict:
            return False, {}
        return True, json_dict

    def clear_slave_info(self):
        mysql_user, pass_str = self.pre_log_restore_param()
        try:
            sql_param = SQLParam(host=self._mysql_ip, port=self._mysql_port, user=mysql_user, passwd=pass_str)
            ret = stop_slave(sql_param)
            if not ret:
                log.warning("stop slave false")
            ret = reset_slave_all(sql_param)
            if not ret:
                log.warning("reset slave false")
            return ret
        finally:
            clear(pass_str)

    def operate_slave_node_in_ap_cluster(self, restore_type):
        log.info(f"restore_type:{restore_type}")
        if restore_type not in [RestoreType.AP_INSTANCE_CLUSTER_SLAVE_NODE, RestoreType.AP_DB_CLUSTER_SLAVE_NODE]:
            log.info(f"Step {MySQLRestoreStep.STOP_SLAVE} has done. pid:{self._p_id} jobId:{self._job_id}")
            self.write_restore_step_info(MySQLRestoreStep.STOP_SLAVE)
            return True
        ret = self.clear_slave_info()
        if not ret:
            log.error(f"clear slave info failed,{self.get_log_comm()}")
            return False
        ret, master_info = self.read_master_status_info()
        if not ret:
            log.error(f"Exec read master status info. pid:{self._p_id} jobId{self._job_id}")
            return False
        cmd_str = get_change_master_cmd(master_info)
        log.info(f"cmd_str:{cmd_str}")
        mysql_user, pass_str = self.pre_log_restore_param()
        try:
            sql_param = SQLParam(host=self._mysql_ip, port=self._mysql_port, user=mysql_user, passwd=pass_str)
            sql_param.sql = cmd_str
            ret, output = exec_mysql_sql_cmd(sql_param)
            if not ret:
                log.error(f"Exec_sql failed. sql:change master. ret:{ret} pid:{self._p_id} jobId{self._job_id}")
                if MysqlExecSqlError.ERROR_ACCESS_DENINED in output:
                    self._error_code = MySQLErrorCode.RESTORE_CHECK_USER_FAILED
                return False
            if not start_slave(sql_param):
                log.error("Failed to start slave. jobId:%s", self._job_id)
                return False
        finally:
            clear(pass_str)
        self.write_restore_step_info(MySQLRestoreStep.STOP_SLAVE)
        return True

    def write_master_info(self):
        """
        仅有AP集群写入master_info，兼容mysql 8.0 默认的master_info_repository=TABLE
        """
        cluster_type = get_cluster_type_from_target_env(self._json_param)
        log.info(f"cluster_type:{cluster_type}")
        if cluster_type != MySQLClusterType.AP:
            return True
        sql_param = self.generate_sql_param()
        master_binlog_file, master_binlog_pos = show_master_status(sql_param=self.generate_sql_param())
        if not master_binlog_file or not master_binlog_pos:
            return False
        master_info_parse_param = {
            "master_port": sql_param.port,
            "master_user": sql_param.user,
            "master_password": sql_param.passwd,
            "master_binlog_file": master_binlog_file,
            "master_binlog_pos": master_binlog_pos
        }
        node_list = self._json_param.get(MySQLJsonConstant.JOB, {}). \
            get(MySQLJsonConstant.TARGETENV, {}).get(MySQLJsonConstant.NODES, [])
        master_host = ""
        for node in node_list:
            if node.get(MySQLJsonConstant.EXTENDINFO, {}).get(MySQLJsonConstant.ROLE, "") == RoleType.ACTIVE_NODE:
                master_host = node.get("endpoint", "")
        master_info_parse_param.update({"master_host": master_host})
        self.set_cache_path()
        master_info_path = os.path.join(self._cache_path, "master_info.json")
        exec_overwrite_file(master_info_path, master_info_parse_param)
        log.info(f"Exec write master status info. {self.get_log_comm()}")
        return True

    def operate_master_node_in_ap_cluster(self, restore_type):
        if restore_type not in [RestoreType.AP_INSTANCE_CLUSTER_MASTER_NODE, RestoreType.AP_DB_CLUSTER_MASTER_NODE]:
            log.info(f"not ap cluster,task done,pid:{self._p_id} jobId:{self._job_id}")
            self.write_restore_step_info(MySQLRestoreStep.OPERATE_MASTER_NODE)
            return True
        ret = self.clear_slave_info()
        if not ret:
            log.warning(f"clear slave info failed,{self.get_log_comm()}")
        ret = self.write_master_info()
        if not ret:
            log.error(f"Exec write master status info. pid:{self._p_id} jobId{self._job_id}")
            return False
        self.write_restore_step_info(MySQLRestoreStep.OPERATE_MASTER_NODE)
        return True

    def get_restore_binlog_dir(self):
        ret, mysql_log_bin_dir = self.get_mysql_log_index_path()
        if os.path.isabs(mysql_log_bin_dir):
            if os.path.isdir(mysql_log_bin_dir):
                return str(mysql_log_bin_dir)
            return str(os.path.dirname(mysql_log_bin_dir))
        else:
            return find_log_bin_path_dir_from_cnf(self.my_cnf_path)

    def wait_mysql_ready(self):
        mysql_user, pass_str = self.pre_log_restore_param()
        try:
            sql_param = self.generate_sql_param()
            sql_param.user = mysql_user
            sql_param.passwd = pass_str
            sql_param.ignore_conn_error = True
            for _ in range(30):
                version = get_version_from_sql(sql_param)
                if version:
                    return
                time.sleep(10)
            log.warning(f"wait mysql ready timeout. pid:{self._p_id} jobId{self._job_id}")
        finally:
            clear(pass_str)
