from enum import IntEnum
from pydantic import BaseModel, Field

class SCP_AuthType(IntEnum):
    PASSWD = 10
    AKSK = 12

class ScpAuthentication(BaseModel):
    auth_type: SCP_AuthType
    user_name: str = Field(None, description='user')
    password: str = Field(None, description='pwd')
    ak: str = Field(None, description='ak')
    sk: str = Field(None, description='sk')
    endpoint: str = Field(None, description='endpoint')
    port: int = Field(0, description='port')
    id: str = Field(None, description='pid')
