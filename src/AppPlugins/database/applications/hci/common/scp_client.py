import os
import requests
from requests.exceptions import RequestException
from hci.services.resource import ResourceSCP
from hci.common.utils import encrypt_with_modulus
from hci.logger import log

class SCPAPIClient:
    def __init__(self, pid, scp_info: ResourceSCP):
        self.pid = pid
        self.scp_info = scp_info
        self.base_url = f"https://{self.scp_info._auth.endpoint}:{self.scp_info._auth.port}"
        # Disable SSL verification if server uses self-signed cert (not recommended for production)
        self.verify_ssl = False

    def get_public_key(self):
        """
        Fetches the public key from the Janus API.
        """
        url = f"{self.base_url}/janus/public-key"
        try:
            response = requests.get(url, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            data = response.json()
            return data.get("data", {}).get("public_key")
        except requests.exceptions.RequestException as e:
            log.error(f"get public key API request failed: {e}")
            return None
    
    def get_auth_token(self):
        """
        Fetches the authentication token from the Janus API.
        """
        url = f"{self.base_url}/janus/authenticate"
        try:
            public_key = self.get_public_key()
            if not public_key:
                log.error("Failed to retrieve public key.")
                return None
            cipher_passwd = encrypt_with_modulus(self.scp_info._auth.password, public_key)
            payload = {
                "auth": {
                    "passwordCredentials": {
                        "username": self.scp_info._auth.user_name,
                        "password": cipher_passwd
                    }
                }
            }
            response = requests.post(url, json=payload, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            data = response.json()
            return data.get("data", {}).get("access", {}).get("token", {}).get("id")
        except requests.exceptions.RequestException as e:
            log.error(f"get auth token API request failed: {e}")
            return None