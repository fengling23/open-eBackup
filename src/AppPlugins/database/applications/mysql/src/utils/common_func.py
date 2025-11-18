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

import configparser
import os
import random
import re
import uuid
from configparser import ConfigParser

import pexpect
import pymysql
from pydantic import BaseModel, Field

from common.common import execute_cmd_list_communicate, retry_when_exception
from common.const import CMDResultInt
from common.exception.common_exception import ErrCodeException
from common.util.cmd_utils import cmd_format
from mysql import log
from mysql.src.common.constant import ExecCmdResult, MySQLType, MysqlExecSqlError, SystemConstant, SQLCMD, \
    MysqlPrivilege, MysqlBackupToolName, MariaDBConstant
from mysql.src.common.error_code import MySQLErrorCode
from mysql.src.protect_mysql_base_utils import check_tool_exist
from common.util.library_utils import add_library

SYSTEM_DATABASE = ["information_schema", "mysql", "performance_schema", "sys"]


class ActionResponse(BaseModel):
    code: int = Field(default=0, description="执行结果")
    body_err: int = Field(None, description="错误码", alias='bodyErr')
    message: str = Field(default='', description="错误信息")
    body_err_params: list = Field(None, description="错误码具体参数", alias="bodyErrParams")


class PermissionInfo(BaseModel):
    user: str = Field(default='root', description='user')
    group: str = Field(default='root', description='group')
    file_mode: str = Field(default='0700', description='mod', alias='fileMode')
    extend_info: dict = Field(default={}, alias='extendInfo')


class SQLParam(object):
    def __init__(self, host: str, port: str | int, user: str, passwd: str, sql="", charset="utf8mb4"):
        self.host = host
        self.port = port
        self.user = user
        self.passwd = passwd
        self.sql = sql
        self.charset = charset
        self.ignore_conn_error = False


def exec_mysql_sql_cmd(sql_param: SQLParam, ignore_sql_error=True):
    try:
        mysql_connection = pymysql.connect(user=sql_param.user, host=sql_param.host, password=sql_param.passwd,
                                           charset=sql_param.charset, port=int(sql_param.port))
    except pymysql.MySQLError as error:
        log.error(f"Connect MySQL service failed!,{error}")
        if sql_param.ignore_conn_error:
            return False, str(error)
        if MysqlExecSqlError.ERROR_ACCESS_DENINED in str(error):
            raise ErrCodeException(MySQLErrorCode.CHECK_AUTHENTICATION_INFO_FAILED, message=str(error)) from error
        raise ErrCodeException(MySQLErrorCode.ERROR_INSTANCE_IS_NOT_RUNNING, message=str(error)) from error
    cursor = mysql_connection.cursor()
    try:
        cursor.execute(sql_param.sql)
        results = cursor.fetchall()
    except Exception as except_str:
        log.error(f"execute sql failed!,execute_sql:{sql_param.sql},{except_str}")
        if ignore_sql_error:
            return False, str(except_str)
        raise except_str
    finally:
        cursor.close()
        mysql_connection.close()
    return True, results


def exec_sql_without_binlog(sql_param: SQLParam, ignore_sql_error=True):
    try:
        mysql_connection = pymysql.connect(user=sql_param.user, host=sql_param.host, password=sql_param.passwd,
                                           charset=sql_param.charset, port=int(sql_param.port))
    except pymysql.Error as error:
        log.error(f"Connect MySQL service failed!,{error}")
        if MysqlExecSqlError.ERROR_ACCESS_DENINED in str(error):
            raise ErrCodeException(MySQLErrorCode.CHECK_AUTHENTICATION_INFO_FAILED, message=str(error)) from error
        raise ErrCodeException(MySQLErrorCode.ERROR_INSTANCE_IS_NOT_RUNNING, message=str(error)) from error
    cursor = mysql_connection.cursor()
    try:
        cursor.execute("set sql_log_bin=0")
        cursor.execute(sql_param.sql)
        results = cursor.fetchall()
        cursor.execute("set sql_log_bin=1")
    except Exception as except_str:
        log.error(f"execute sql failed!,execute_sql:{sql_param.sql},{except_str}")
        if ignore_sql_error:
            return False, str(except_str)
        raise except_str
    finally:
        cursor.close()
        mysql_connection.close()
    return True, results


def validate_my_cnf(my_cnf_path):
    if not os.path.exists(my_cnf_path):
        return False
    if os.path.isdir(my_cnf_path):
        return False
    mysql_parser = ConfigParser(allow_no_value=True, strict=False)
    try:
        mysql_parser.read(my_cnf_path)
    except configparser.Error:
        return False
    return mysql_parser.has_section("mysqld")


def find_default_my_cnf_path():
    def parse_file():
        for line in output.splitlines(False):
            if "my.cnf" not in line:
                continue
            for i in line.split(" "):
                if os.access(i, os.F_OK):
                    return True, i
        return False, ""

    # 命令硬编码，使用subprocess.getstatusoutput接口无安全风险
    ret, output, _ = execute_cmd_list_communicate(["mysql --help", "grep -A 1 'Default options'", "grep my.cnf"])
    if ret == ExecCmdResult.SUCCESS:
        # 过滤一些警告信息
        result, file_path = parse_file()
        if result:
            return True, file_path
    if validate_my_cnf("/etc/my.cnf"):
        return True, "/etc/my.cnf"
    return False, ""


def find_log_bin_path_dir(sql_param: SQLParam, my_cnf_path):
    sql_param.sql = "show variables like 'log_bin_index'"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if ret and output:
        log.info("query log_bin_index success")
        log_bin_index_path = output[0][1].strip()
        return os.path.dirname(log_bin_index_path)
    return find_log_bin_path_dir_from_cnf(my_cnf_path)


def find_log_bin_path_dir_from_cnf(my_cnf_path: str) -> str:
    return find_conf_dir_from_cnf(my_cnf_path, "log_bin")


def find_undo_dir_from_cnf(my_cnf_path: str) -> str:
    return find_conf_dir_from_cnf(my_cnf_path, "innodb_undo_directory")


def find_conf_dir_from_cnf(my_cnf_path: str, key: str) -> str:
    key_path = get_conf_by_key(my_cnf_path, key)
    log.info(f"key_path:{key_path}")
    if not key_path:
        return get_conf_by_key(my_cnf_path, "datadir")
    if os.path.isabs(key_path):
        if os.path.isdir(key_path):
            return str(key_path)
        return str(os.path.dirname(key_path))
    datadir = get_conf_by_key(my_cnf_path, "datadir")
    log.info(f"datadir:{datadir}")
    key_dir_path = os.path.abspath(os.path.join(datadir, key_path))
    if os.path.isdir(key_dir_path):
        return str(key_dir_path)
    return str(os.path.dirname(key_dir_path))


def ignore_line_optionxform(option):
    # 忽略中划线，一律用下划线取值
    return option.replace('-', '_')


def get_conf_by_key(my_cnf_path, key: str, section: str = "mysqld", default_value: str = "") -> str:
    if os.path.exists(my_cnf_path):
        conf_path = my_cnf_path
    else:
        _, conf_path = find_default_my_cnf_path()
    mysql_parser = configparser.ConfigParser(allow_no_value=True, strict=False, delimiters="=",
                                             comment_prefixes="#", inline_comment_prefixes="#")
    mysql_parser.optionxform = ignore_line_optionxform
    try:
        mysql_parser.read(conf_path)
    except configparser.Error as err:
        log.error(f"parse config file error,config_path:{conf_path},error:{err}")
        return ""
    if not mysql_parser.has_section(section):
        log.error(f"config file:{conf_path} has no section:{section}")
        return ""
    if mysql_parser.has_option(section, key):
        return mysql_parser.get(section, key).strip()
    log.warn(f"config file:{conf_path} has no key:{key}")
    if default_value:
        return default_value
    return ""


def update_conf_by_key(my_cnf_path, key: str, value: str, section: str = "mysqld"):
    if os.path.exists(my_cnf_path):
        conf_path = my_cnf_path
    else:
        _, conf_path = find_default_my_cnf_path()
    log.info(f"conf_path:{conf_path}")
    config = configparser.ConfigParser(allow_no_value=True, strict=False, delimiters="=",
                                       comment_prefixes="#", inline_comment_prefixes="#")
    config.optionxform = ignore_line_optionxform
    config.read(conf_path)
    config.set(section, key, value)
    with open(conf_path, 'w') as configfile:
        config.write(configfile)


def remove_conf_by_key(my_cnf_path, key: str, section: str = "mysqld"):
    if os.path.exists(my_cnf_path):
        conf_path = my_cnf_path
    else:
        _, conf_path = find_default_my_cnf_path()
    config = configparser.ConfigParser(allow_no_value=True, strict=False, delimiters="=",
                                       comment_prefixes="#", inline_comment_prefixes="#")
    config.optionxform = ignore_line_optionxform
    config.read(conf_path)
    config.remove_option(section=section, option=key)
    with open(conf_path, 'w') as configfile:
        config.write(configfile)


def get_version_from_sql(sql_param: SQLParam):
    sql_param.sql = "show variables like 'version'"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret:
        return ""
    return output[0][1]


def get_data_dir_from_sql(sql_param: SQLParam):
    sql_param.sql = "show variables like 'datadir'"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret:
        return ""
    return output[0][1]


def get_binlog_filenames(sql_param: SQLParam):
    sql_param.sql = "show binary logs"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret or not output:
        return []
    binlog_filenames = []
    for line in output:
        log_name = line[0]
        file_size = line[1]
        if int(file_size) > 0:
            binlog_filenames.append(log_name)
    return binlog_filenames


def get_data_dir_from_conf(my_cnf_path: str):
    return get_conf_by_key(my_cnf_path, "datadir")


def get_slave_info(sql_param: SQLParam):
    sql_param.sql = "show slave status"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret:
        return []
    if not output:
        return []
    info_line_array = []
    for line in output:
        info_line_array.append(line)
    return info_line_array


def stop_eapp_slave(sql_param: SQLParam, slave_info):
    for master_info in slave_info:
        master_host = str(master_info[1])
        sql_param.sql = f"stop slave for channel '{master_host}'"
        ret, output = exec_mysql_sql_cmd(sql_param)
        log.info(f"stop slave for channel:ret:{ret},output:{output}")
        if not ret:
            sql_param.sql = f"stop slave"
            ret, output = exec_mysql_sql_cmd(sql_param)
            log.info(f"stop slave:ret:{ret},output:{output}")
        if not ret:
            return False
    return True


@retry_when_exception(retry_times=5, delay=random.randint(15, 30), logger=log)
def reset_slave_all(sql_param: SQLParam):
    result = get_slave_info(sql_param)
    if result and not stop_eapp_slave(sql_param, result):
        raise Exception(f"reset slave all failed")
    sql_param.sql = "reset slave all"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if ret:
        return True
    raise Exception(f"reset slave all failed,{output}")


def reset_slave_all_retry(sql_param: SQLParam):
    try:
        reset_slave_all(sql_param)
        return True
    except Exception as err:
        log.error(f"reset_slave_all retry error,{err}")
        return False


def reset_master(sql_param: SQLParam):
    sql_param.sql = "reset master"
    ret, output = exec_mysql_sql_cmd(sql_param)
    log.info(f"reset_master:{ret},output:{output}")
    return ret


def get_master_ips(sql_param: SQLParam):
    result = get_slave_info(sql_param)
    master_ips = set()
    for info in result:
        master_ips.add(info[1])
    return master_ips


def get_master_info(sql_param: SQLParam):
    result = get_slave_info(sql_param)
    if not result:
        return []
    master_info_lst = []
    for master_info in result:
        # 1 3 两行分别是主机名和端口,如果能查询到slave信息，则有这两行
        master_host = str(master_info[1])
        master_port = str(master_info[3])
        master_info_lst.append({"host": master_host, "port": master_port})
    log.info(f"master_info_lst:{master_info_lst}")
    return master_info_lst


def check_cluster_sync_status(sql_param: SQLParam):
    result = get_slave_info(sql_param)
    for info in result:
        # 第35行，记录的是SLAVE IO ERROR列
        if info[35].strip():
            log.error("Data sync error. error:%s", info[35])
            return False, info[35]
    return True, ""


def get_log_bin_from_sql(sql_param: SQLParam):
    sql_param.sql = "show variables like 'log_bin'"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret:
        log.error("execute show variables like 'log_bin' error")
        return ""
    return output[0][1]


def get_databases_from_sql(sql_param: SQLParam, instance_id: str, instance_name: str, version):
    sql_param.sql = "show databases"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret:
        return []
    database_list = []
    for database_info in output:
        database = database_info[0]
        if database in SYSTEM_DATABASE:
            continue
        # 数据库test在maria版本10.5.16-MariaDB-log时，是默认数据库
        if database == "test" and version == "10.5.16-MariaDB-log":
            continue
        if database.__contains__('#mysql50#'):
            continue
        database_uuid = str(uuid.uuid5(uuid.NAMESPACE_X500, instance_id + MySQLType.SUBTYPE
                                       + instance_name + database))
        resource = {
            "id": database_uuid,
            "name": database,
            "parentId": instance_id,
            "parentName": instance_name
        }
        database_list.append(resource)
    return database_list


def get_privilege_from_sql(sql_param: SQLParam, host):
    sql_param.sql = f"show grants for '{sql_param.user}'@'{host}';"
    ret, privilege_out = exec_mysql_sql_cmd(sql_param)
    if not ret:
        return []
    privilege_set = set()
    for privilege_str in privilege_out:
        match = re.search(r"GRANT\s+(.*?)\s+ON", privilege_str[0])
        if not match:
            continue
        privilege_array = match.group(1).split(",")
        for privilege in privilege_array:
            privilege_set.add(privilege.strip())
    return list(privilege_set)


def get_pxc_info(sql_param: SQLParam):
    sql_param.sql = "show status like 'wsrep_incoming_addresses'"
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret or not output:
        return []
    pxc_info = list()
    for node in output[0][1].split(","):
        node_info = node.split(":")
        pxc_info.append({"ip": node_info[0], "port": node_info[1]})
    return pxc_info


def get_instant_tables(sql_param: SQLParam, version: str):
    if str(version) not in SystemConstant.UNSUPPORTED_INSTANT_VERSION:
        return []
    sql_param.sql = SQLCMD.select_instant
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret or not output:
        return []
    instant_table_names = []
    for i in output:
        table_full_name = i[0]
        instant_table_names.append(str(table_full_name).replace("/", "."))
    return instant_table_names


def flush_logs(sql_param: SQLParam):
    sql_param.sql = SQLCMD.flush_logs
    ret, output = exec_mysql_sql_cmd(sql_param)
    if not ret:
        return False
    return True


def contains_all_elements(arr_total, arr_sub):
    for item in arr_sub:
        if item not in arr_total:
            return False
    return True


def contains_any_elements(arr_total, arr_sub):
    for item in arr_sub:
        if item in arr_total:
            return True
    return False


def build_body_param(code: int, body_error: int, message: str):
    params = {
        "code": code,
        "bodyErr": body_error,
        "message": message
    }
    return params


def get_value(param, key, default_value=""):
    if not param:
        return default_value
    return_value = param.get(key)
    if return_value:
        return return_value
    return default_value


def exec_cmd_spawn(cmd, passwd, library_path="", xtrabackup_cmd=False):
    child = None
    try:
        if xtrabackup_cmd and library_path:
            os.environ['LD_LIBRARY_PATH'] = library_path
        if not xtrabackup_cmd:
            os.environ['LD_LIBRARY_PATH'] = ""
        log.info(f"library_path:{os.environ.get('LD_LIBRARY_PATH', '')}")
        child = pexpect.spawn(cmd, timeout=None, env=(os.environ.copy()))
    except Exception as exception_str:
        log.exception(exception_str)
        log.error(f"Spawn except an exception.")
        if child:
            child.close()
        return CMDResultInt.FAILED.value, "cmd error"
    try:
        ret_code = child.expect(["Enter password:", "Failed to connect to MySQL server",
                                 pexpect.TIMEOUT, pexpect.EOF])
        log.info(f"ret_code:{ret_code}")
    except Exception as exception_str:
        log.exception(exception_str)
        # 此处不打印异常，异常会显示用户名
        log.error(f"Exec cmd except an exception.")
        child.close()
        return CMDResultInt.FAILED.value, "cmd exception"
    if ret_code != CMDResultInt.SUCCESS.value:
        log.error(f"Exec cmd failed.")
        child.close()
        return CMDResultInt.FAILED.value, "cmd error"
    try:
        child.sendline(passwd)
        out_str = child.read()
    except Exception as exception_str:
        log.exception(exception_str)
        log.error(f"Exec cmd except an exception.")
        child.close()
        return CMDResultInt.FAILED.value, "cmd read exception"
    child.close()
    return child.exitstatus, str(out_str)


def source_sql_script(sql_param: SQLParam, sql_path):
    cmd_str = cmd_format("mysql -u{} -h{} -P{} -p -e 'set sql_log_bin=0; source {};set sql_log_bin=1'",
                         sql_param.user, sql_param.host, sql_param.port, sql_path)
    ret, output = exec_cmd_spawn(cmd_str, sql_param.passwd)
    log.info(f"ret:{ret}, output:{output}")
    if ret != CMDResultInt.SUCCESS.value:
        return False, ""
    return True, output


def get_backup_tool_name(version: str, tool_path: str = "", ld_library_path=""):
    if tool_path and check_tool_exist(tool_path, ld_library_path):
        return tool_path
    if MysqlPrivilege.is_mariadb(version):
        if version.startswith("5."):
            return MysqlBackupToolName.XTRBACKUP2
        return MysqlBackupToolName.MARIADBBACKUP
    if version.startswith("8.0"):
        return MysqlBackupToolName.XTRBACKUP8
    return MysqlBackupToolName.XTRBACKUP2


def is_support_undo_dir(version):
    if MariaDBConstant.MARIADB in version and version.startswith("5."):
        return False
    if version.startswith("5.5"):
        return False
    return True
