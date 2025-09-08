from enum import IntEnum
from pydantic import BaseModel, Field

class SCP_AuthType(IntEnum):
    PASSWD = 10
    AKSK = 12

class SCP_RetryTimes(IntEnum):
    Value = 5

class HCISubType:
    """
    HCI子任务涉及的类型
    """
    SUBTYPE_DISK = "HCIDisk"
    SUBTYPE_VM = "HCIVm"
    SUBTYPE_HOST = "HCIHost"
    SUBTYPE_HCI = "HCI"
    SUBTYPE_HOSTPOOL = "HCIHostPool"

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