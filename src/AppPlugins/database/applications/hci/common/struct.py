from enum import IntEnum
from pydantic import BaseModel, Field

class SCP_AuthType(IntEnum):
    PASSWD = 10
    AKSK = 12

class ScpAuthentication(BaseModel):
    auth_type: SCP_AuthType
    user_name: str
    password: str
    ak: str
    sk: str
    endpoint: str
    port: int
    id: str = Field(None, description='pid')