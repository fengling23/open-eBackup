import json
import math
import os
import binascii

from pydantic.types import UUID4
from common.common_models import Copy
from common.cleaner import clear
from common.common import execute_cmd, check_path_legal, exec_rpc_tool_cmd
from common.const import ParamConstant, SysData, RpcToolInterface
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

def report_copy_info_by_rpc_tool(job_id, copy_info:dict, cache_path):
    input_path = os.path.realpath(os.path.join(cache_path, f"copy_info_in_{job_id}"))
    output_path = os.path.realpath(os.path.join(cache_path, f"copy_info_out_{job_id}"))
    params = dict()
    params["copy"] = copy_info
    params["jobId"] = job_id
    try:
        exec_overwrite_file(input_path, params)
        if not exec_rpc_tool_cmd(RpcToolInterface.REPORT_COPY_INFO, input_path, output_path):
            err_msg = "Report backup copy information failed"
            raise Exception(f"{ParamConstant.BIN_PATH}/rpctool.sh {err_msg}")
    finally:
        for tmp_path in (input_path, output_path):
            if os.path.isfile(tmp_path):
                log.info("Remove temp copy info file: %s.", tmp_path)
                os.remove(tmp_path)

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