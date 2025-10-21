import json
import math
import os
import binascii
import uuid

from pydantic.types import UUID4
from common.common_models import Copy
from common.cleaner import clear
from common.common import execute_cmd, check_path_legal
from common.const import ParamConstant, SysData, RpcToolInterface, CMDResult
from common.util.exec_utils import exec_overwrite_file, exec_mkdir_cmd, exec_write_file_without_x_permission
from hci.logger import log

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.backends import default_backend


#from binascii import a2b_hex, b2a_hex
#from Crypto.PublicKey import RSA
#from Crypto.Cipher import PKCS1_v1_5
#from Crypto.Util.number import bytes_to_long

SCP_PENDING_TIMEOUT = 60 * 60

#def encrypt_with_modulus_old(content, modulus=None):
#    content = content.encode('utf-8')
#    e = 65537
#    n = bytes_to_long(a2b_hex(modulus))
#    rsa_key = RSA.construct((n, e))
#    # generate/export public key
#    public_key = rsa_key.publickey()
#    cipher = PKCS1_v1_5.new(public_key)
#    content = cipher.encrypt(content)
#    content = b2a_hex(content)
#    return str(content.decode('utf-8'))

def encrypt_with_modulus(content, modulus=None):
    content_bytes = content.encode('utf-8')
    e = 65537
    n = int(modulus, 16)
    public_numbers = rsa.RSAPublicNumbers(e, n)
    public_key = public_numbers.public_key(default_backend())
    encrypted = public_key.encrypt(
        content_bytes,
        padding.PKCS1v15()
    )
    return binascii.b2a_hex(encrypted).decode('utf-8')


def get_uuid_last_section(uid: UUID4):
    return str(uid).split('-')[-1]

def read_param_file(file_path):
    """
    解析参数文件
    :return:
    """
    if not os.path.isfile(file_path):
        raise Exception(f"File:{file_path} not exist")
    try:
        with open(file_path, "r", encoding='UTF-8') as f:
            json_dict = json.loads(f.read())
    except Exception as e:
        raise Exception("parse param file failed") from e
    return json_dict

def get_id_last_section(task_id: str):
    return task_id.split('-')[-1]

def size_to_byte(size: str):
    if 'i' not in size:
        return int(size)
    else:
        size_len = len(size) - 2
        size_unit = size[size_len:len(size)]
        size_map = dict()
        size_map['Ei'] = 6
        size_map['Pi'] = 5
        size_map['Ti'] = 4
        size_map['Gi'] = 3
        size_map['Mi'] = 2
        size_map['Ki'] = 1
        if size_unit in size_map.keys():
            return int(size[0:size_len]) * math.pow(1024, size_map[size_unit])
        else:
            return 0

def validate_ip_str(ip: str):
    return (ip is not None) and ([True] * 4 == [x.isdigit() and 0 <= int(x) <= 255 for x in ip.split(".")])

def validate_port_str(port: str):
    return (port is not None) and (1024 < int(port) <= 65535)

def validate_auth_str(auth_info: str):
    return bool(auth_info and auth_info.strip())

def validate_cmd_strs(strs):
    if type(strs) == int:
        return True
    strs = strs.replace('-', '')
    strs = strs.replace('.', '')
    return strs.isalnum()

def get_env_variable(str_env_variable: str):
    env_variable = ''
    input_str = json.loads(SysData.SYS_STDIN)
    if input_str.get(str_env_variable):
        env_variable = input_str.get(str_env_variable)
    return env_variable

def clean_sys_data():
    clear(SysData.SYS_STDIN)

def _clean_dict(config):
    for key, value in config.items():
        if isinstance(value, dict):
            _clean_dict(value)
        elif isinstance(value, list):
            _clean_list(value)
        else:
            _clean_str(config[key])
        _clean_str(key)

def _clean_list(lists):
    for item in iter(lists):
        if isinstance(item, dict):
            _clean_dict(item)
        elif isinstance(item, list):
            _clean_list(item)
        else:
            _clean_str(item)

def _clean_str(secret):
    if not isinstance(secret, str) or len(secret) == 1:
        return
    clear(secret)

def get_task_timeout(timeout: str, default_timeout=SCP_PENDING_TIMEOUT):
    try:
        timeout = json.loads(timeout)
        days = int(timeout.get("days", 0))
        hours = int(timeout.get("hours", 0))
        minutes = int(timeout.get("minutes", 0))
        seconds = int(timeout.get("seconds", 0))
        task_timeout = 24 * 60 * 60 * days + 60 * 60 * hours + 60 * minutes + seconds
    except Exception as e:
        log.exception(f"Parse time error, err is {e}.")
        task_timeout = 0
    return task_timeout if task_timeout > 0 else default_timeout

def write_tmp_file(context, file_path):
    path_white_list = [ParamConstant.PARAM_FILE_PATH, ParamConstant.RESULT_PATH]
    for single_path in path_white_list:
        if check_path_legal(file_path, single_path):
            exec_overwrite_file(file_path, context)
            return
            # 传进来的path不在/tmp/目录下不合法
    raise Exception(f"File not legal")

def read_json_file(file_path):
    if not os.path.isfile(file_path):
        raise Exception(f"File not exist")
    try:
        with open(file_path, "r", encoding='UTF-8') as file_obj:
            json_dict = json.loads(file_obj.read())
    except Exception as exception:
        raise Exception("parse param file failed") from exception
    return json_dict

def exec_rc_tool_cmd(cmd, in_param, unique_id):
    """
    执行rc_tool命令
    @@param cmd: 需要执行的命令
    @@param in_param: 需要写入输入文件的命令参数
    @@param unique_id: 输入输出文件唯一标识
    @@return result:bool 命令执行结果
    @@return output:string 命令输出
    """
    random_id = str(uuid.uuid4())
    input_file_path = os.path.join(ParamConstant.PARAM_FILE_PATH,
                                   ParamConstant.INPUT_FILE_PREFFIX + unique_id + random_id)
    output_file_path = os.path.join(ParamConstant.RESULT_PATH,
                                    ParamConstant.OUTPUT_FILE_PREFFIX + unique_id + random_id)
    try:
        write_tmp_file(in_param, input_file_path)
    except Exception as exception_str:
        log.error(f"Write param file exception. {exception_str}")
        if os.path.exists(input_file_path):
            os.remove(input_file_path)
        return False, ""
    cmd = f"{os.path.join(ParamConstant.BIN_PATH, 'rpctool.sh')} {cmd} {input_file_path} {output_file_path}"
    ret, out, err = execute_cmd(cmd)
    if os.path.exists(input_file_path):
        os.remove(input_file_path)
    if ret != CMDResult.SUCCESS:
        log.error(f"An error occur in execute cmd. ret:{ret}. out: {out} err:{err}")
        return False, ""
    output = read_json_file(output_file_path)
    if os.path.exists(output_file_path):
        os.remove(output_file_path)
    if not output:
        log.error(f"Output is null.")
        return False, ""
    return True, output

def report_copy_info_by_rpc_tool(job_id, copy_info:dict):
    if not exec_rc_tool_cmd(RpcToolInterface.REPORT_COPY_INFO, copy_info, job_id):
        err_msg = "Report backup copy information failed"
        raise Exception(f"{ParamConstant.BIN_PATH}/rpctool.sh {err_msg}")

def trim_object(obj):
    if type(obj) is dict:
        for key in list(obj):
            # filter invalid values: None/{}/[]
            if obj[key]:
                obj[key] = trim_object(obj[key])
            if type(obj[key]) is not bool and not obj[key]:
                del obj[key]
        return obj
    elif type(obj) is list:
        new_obj = []
        for item in obj:
            # filter invalid values: None/{}/[]
            if item:
                item = trim_object(item)
            if type(item) is bool or item:
                new_obj.append(trim_object(item))
        return new_obj
    else:
        return obj

def exec_rpc_tool_cmd(api_name, in_path, out_path):
    rpc_tool_path = os.path.realpath(os.path.join(ParamConstant.BIN_PATH, 'rpctool.sh'))
    rpc_tool_cmd = f"{rpc_tool_path} {api_name} {in_path} {out_path}"
    log.info(f"Start executing rpc tool command: {rpc_tool_cmd}.")
    return_code, out, err = execute_cmd(rpc_tool_cmd)
    if return_code != CMDResult.SUCCESS.value:
        log.error(f"Execute rpc tool command failed, return code: {return_code}, "
                        f"out: {out}, err: {err}.")
        return False
    log.info(f"Execute rpc tool command success.")
    return True

def ubc_add_whitelist(job_id, ip_list_str, cache_repo_path):
    log.info("Begin to send msg to ubc.")
    tmp_id = uuid.uuid4()
    input_path = os.path.realpath(os.path.join(cache_repo_path,
                                                f"ip_list_input{job_id}_P{tmp_id}"))
    output_path = os.path.realpath(os.path.join(cache_repo_path,
                                                f"ip_list_output{job_id}_P{tmp_id}"))
    params = dict()
    params["jobId"] = job_id
    params["ipListStr"] = ip_list_str
    try:
        exec_overwrite_file(input_path, params)
        if not exec_rpc_tool_cmd(RpcToolInterface.ADD_IP_WHITE_LIST, input_path, output_path):
            raise Exception("Send msg to ubc add whitelist failed.")
    finally:
        for tmp_path in (input_path, output_path):
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
    return

import os

def split_directory(path):
    normalized_path = os.path.normpath(path)
    sep = '/' 
    
    if normalized_path == sep:
        return (normalized_path, "")
    
    start_idx = 1 if normalized_path.startswith(sep) else 0
    first_sep_idx = normalized_path.find(sep, start_idx)  
    
    if first_sep_idx == -1:
        return (normalized_path, "")
    
    first_part = normalized_path[:first_sep_idx + 1]
    remaining_part = normalized_path[first_sep_idx + 1:]
    
    return (first_part, remaining_part)