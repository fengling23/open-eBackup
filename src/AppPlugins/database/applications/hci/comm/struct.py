from enum import IntEnum
from pydantic import BaseModel, Field

class SCP_AuthType(IntEnum):
    PASSWD = 10
    AKSK = 12

class RemoteProtocol:
    PROTOCAL_NFS_CIFS = 3

class SCP_RetryTimes(IntEnum):
    Value = 10

class HCISubType:
    """
    HCI子任务涉及的类型
    """
    SUBTYPE_DISK = "HCIDisk"
    SUBTYPE_VM = "HCIVm"
    SUBTYPE_HOST = "HCIHost"
    SUBTYPE_HCI = "HCI"
    SUBTYPE_HOSTPOOL = "HCIHostPool"
    SUBTYPE_PORTGRP = "PortGroup"
    SUBTYPE_STORAGEPOOL = "StoragePool"

class ScpAuthentication(BaseModel):
    auth_type: SCP_AuthType
    user_name: str = Field(None, description='user')
    password: str = Field(None, description='pwd')
    ak: str = Field(None, description='ak')
    sk: str = Field(None, description='sk')
    endpoint: str = Field(None, description='endpoint')
    port: int = Field(0, description='port')
    id: str = Field(None, description='pid')

class ActionResponse(BaseModel):
    code: int = Field(default=0, description="执行结果")
    body_err: int = Field(None, description="错误码", alias='bodyErr')
    message: str = Field(default='', description="错误信息")
    body_err_params: list = Field(None, description="错误码具体参数", alias="bodyErrParams")

class Progress:
    """
    进度上报常量，按照前置、备份中、后置三个阶段上报，规定可上报进度分别为30/40/30
    """
    PROGRESS_THIRTY = 30
    PROGRESS_FORTY = 40
    PROGRESS_ZERO = 0
    PROGRESS_HUNDRED = 100

class ScpHttpErro:
    HTTP_UNAUTH = 401
    HTTP_UNAVAILABLE = 500
    HTTP_INTERNAL_ERROR = 503

class BackupErrCode:
    BACKUP_SUCCESS = 0
    BACKUP_FAILED  = 1
    BACKUP_FAILED_STORAGE = 2

class RestoreErrCode:
    RESTORE_SUCCESS = 0
    RESTORE_FAILED  = 1
    RESTORE_VM_STATUS_ERR = 2
class LivemountErrCode:
    LIVEMOUNT_SUCCESS = 0
    LIVEMOUNT_FAILED  = 1

class RestoreJobType:
    """
    恢复任务类型
    """
    NORMAL_RESTORE = 1
    INSTANT_RESTORE = 2
    FINE_GRAINED_RESTORE = 3