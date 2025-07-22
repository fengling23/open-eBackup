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
    
    def list_all_servers(self):
        """
        Lists all servers from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/servers"
        try:
            token = self.get_auth_token()
            if not token:
                log.error("Failed to retrieve authentication token.")
                return None
            headers = {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=headers, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"list all servers API request failed: {e}")
            return None, 0

    def list_all_hosts(self):
        """
        Lists all hosts from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/hosts"
        try:
            token = self.get_auth_token()
            if not token:
                log.error("Failed to retrieve authentication token.")
                return None
            headers = {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=headers, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"list all hosts API request failed: {e}")
            return None, 0

    def list_all_clusters(self):
        """
        Lists all clusters from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/clusters"
        try:
            token = self.get_auth_token()
            if not token:
                log.error("Failed to retrieve authentication token.")
                return None
            headers = {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=headers, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"list all hosts API request failed: {e}")
            return None, 0

    def list_all_storages(self):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/storages"
        try:
            token = self.get_auth_token()
            if not token:
                log.error("Failed to retrieve authentication token.")
                return None
            headers = {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=headers, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None, 0