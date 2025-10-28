import os
import requests
import time
import subprocess
import json
import copy

from common.common_models import QueryClusterResponse
from hci.comm.utils import encrypt_with_modulus
from hci.logger import log
from hci.comm.struct import ScpAuthentication, SCP_RetryTimes, ScpHttpErro

class SCPAPIClient:
    def __init__(self, pid, auth_info: ScpAuthentication):
        self.pid = pid
        self._auth_info = auth_info
        self.base_url = f"https://{self._auth_info.endpoint}:{self._auth_info.port}"
        self.verify_ssl = False
        self._auth_info.token = self.get_auth_token()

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

    def check_sanfor_backup_exists(self):
        """
        get backup cmd path.
        """
        cmd = ["which", "sanfor_backup"]
        try:
            result = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            return result.returncode == 0
        except Exception as e:
            log.error(f"sanfor backup found err: {e}")
            return False

    def get_auth_token(self):
        """
        Fetches the authentication token from the Janus API.
        """
        url = f"{self.base_url}/janus/authenticate"
        try:
            public_key = self.get_public_key()
            if not public_key:
                log.error("failed to retrieve public key.")
                return None
            cipher_passwd = encrypt_with_modulus(self._auth_info.password, public_key)
            payload = {
                "auth": {
                    "passwordCredentials": {
                        "username": self._auth_info.user_name,
                        "password": cipher_passwd
                    }
                }
            }
            response = requests.post(url, json=payload, verify=self.verify_ssl)
            response.raise_for_status()
            data = response.json()
            token = data.get("data", {}).get("access", {}).get("token", {}).get("id", None)
            total = 0
            while token is None and total < SCP_RetryTimes.Value:
                time.sleep(5)
                response = requests.post(url, json=payload, verify=self.verify_ssl)
                response.raise_for_status()
                data = response.json()
                token = data.get("data", {}).get("access", {}).get("token", {}).get("id")
                total = total + 1
            return token
        except requests.exceptions.RequestException as e:
            log.exception(f"get auth token request failed: {e}")
            return None

    def do_query_cluster(self):
        """
        查询集群信息
        """
        url = f"{self.base_url}/janus/20180725/platform"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            query_response = QueryClusterResponse()
            query_response.uuid = response.json().get("data", {}).get("region_info", {}).get("region_uuid", None)
            query_response.endpoint = self.base_url
            query_response.type = "HCI"
            query_response.sub_type = "HCI"
            query_response.extend_info = dict()
            scp_version = response.json().get("data", {}).get("version", None)
            if scp_version is None:
                log.error("get version info failed")
                return None
            query_response.extend_info.update({"version": scp_version})
            log.info(f"query cluster succeed! Version={scp_version}, req_id={self.pid}")
            return query_response
        except requests.exceptions.RequestException as e:
            log.error(f"query cluster api request failed: {e}")
            return None

    def list_all_vms(self, page_no=0, page_size=0):
        """
        Lists all servers from the Janus API.
        """
        if page_size == 0:
            url = f"{self.base_url}/janus/20180725/servers"
        else:
            url = f"{self.base_url}/janus/20180725/servers?page_num={page_no}&page_size={page_size}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None, 0
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"list all servers API request failed: {e}")
            return None, 0

    def list_vm_info(self, vm_id):
        """
        Lists all servers from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {})
        except requests.exceptions.RequestException as e:
            log.error(f"list all servers API request failed: {e}")
            return None

    def list_all_hosts(self, page_no=0, page_size=0):
        """
        Lists all hosts from the Janus API.
        """
        if page_size == 0:
            url = f"{self.base_url}/janus/20180725/hosts"
        else:
            url = f"{self.base_url}/janus/20180725/hosts?page_num={page_no}&page_size={page_size}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None, 0
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"list all hosts API request failed: {e}")
            return None, 0

    def list_all_azs(self, page_no=0, page_size=0):
        """
        Lists all clusters from the Janus API.
        """
        if page_size == 0:
            url = f"{self.base_url}/janus/20180725/azs"
        else:
            url = f"{self.base_url}/janus/20180725/azs?page_num={page_no}&page_size={page_size}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None, 0
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", None), response.json().get("data", {}).get("total_size", None)
        except requests.exceptions.RequestException as e:
            log.error(f"list all hosts API request failed: {e}")
            return None, 0

    def list_all_storage(self, page_no=0, page_size=0):
        """
        Queries the storage information from the Janus API.
        """
        url = None
        if page_size == 0:
            url = f"{self.base_url}/janus/20180725/storages"
        else:
            url = f"{self.base_url}/janus/20180725/storages?page_num={page_no}&page_size={page_size}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None, 0
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None, 0

    def list_all_storage_tags(self, az_id):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/storages/tags?az_id={az_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()
            return response.json().get("data", [])
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None

    def list_all_bvswitch(self, page_no=0, page_size=0):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/classic-bvswitches?page_num={page_no}&page_size={page_size}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None, 0

    def query_task_status(self, task_id):
        """
        Queries the status of a task by its ID.
        """
        url = f"{self.base_url}/janus/20210725/tasks/{task_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return "failure", 0
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("status"), response.json().get("data", {}).get("progress", 0)
        except requests.exceptions.RequestException as e:
            log.error(f"create snapshot for vm API request failed: {e}")
            return "failure", 0

    def create_snapshot_for_vm(self, vm_id, name, description):
        """
        Creates a snapshot for the specified vm.
        """
        url = f"{self.base_url}/janus/20210725/servers/{vm_id}/snapshots"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            payload = {
                "name": name, 
                "description": description
            }
            response = requests.post(url, json=payload, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.post(url, json=payload, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"snapshot for vm {vm_id} created successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to create snapshot for vm {vm_id}. Status: {status}")
                    return None
                else:
                    log.info(f"Snapshot creation in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            return response.json().get("data", {}).get("resource_id", {})
        except requests.exceptions.RequestException as e:
            log.error(f"create snapshot for vm API request failed: {e}")
            return None

    def update_cbt(self, vm_id, cbt_status):
        """
        Opens cbt for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/cbt/status"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            payload = {"action": cbt_status}
            response = requests.put(url, json=payload, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.put(url, json=payload, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"cbt for vm {vm_id} opened successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to open cbt for vm {vm_id}. Status: {status}")
                    return False
                else:
                    log.info(f"cbt opening in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"cbt opened successfully for vm {vm_id}.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to open cbt for vm {vm_id}: {e}")
            return False

    def query_cbt_status(self, vm_id):
        """
        Queries the cbt status for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/cbt/status"
        try:
            is_reset = False
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            if response.status_code == ScpHttpErro.HTTP_UNAVAILABLE:
                if self.update_cbt(vm_id, "reset") is True:
                    is_reset = True
                    response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()
            return response.json().get("data", {}).get("is_enabled", False), is_reset
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to query cbt for vm {vm_id}: {e}")
            return None, False

    def get_disk_list(self, snap_id, vm_id):
        """
        Retrieves the list of disks for the specified snapshot and vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/snapshots/{snap_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            diskinfo_list = response.json().get("data", {}).get("vmconf", {}).get("hardware_option", {}).get("disks", [])
            disk_list = []
            for disk in diskinfo_list:
                device_id = disk.get("device_id")
                if device_id is None or device_id.strip() == "":
                    continue
                size_gb_raw = disk.get("size_gb")
                try:
                    size_gb = int(str(size_gb_raw).strip())
                except (ValueError, TypeError):
                    continue
                if size_gb <= 0:
                    continue
                disk_list.append((device_id, size_gb))
            return disk_list
        except requests.exceptions.RequestException as e:
            log.error(f"get disk list failed to retrieve disk list for vm {vm_id} and snapshot {snap_id}: {e}")
            return None

    def get_vm_disk_size(self, vm_id, snap_id, disk_id):
        """
        Retrieves the size of the specified disk for the given vm and snapshot.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/snapshots/{snap_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return 0
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            diskinfo_list = response.json().get("data", {}).get("vmconf", {}).get("hardware_option", {}).get("disks", [])
            for disk in diskinfo_list:
                if disk.get("device_id") == disk_id:
                    return disk.get("size_gb", 0)
            return 0
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to retrieve disk size for vm {vm_id}, snapshot {snap_id}, disk {disk_id}: {e}")
            return 0

    def get_vm_disk_changed_areas(self, vm_id, disk_id, snap_id, checkpoint_id, offset):
        """
        Retrieves the changed disk areas for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/cbt/changed-areas"
        params = {
            "disk_id": disk_id,
            "snapshot_id": snap_id,
            "checkpoint_id": checkpoint_id,
            "start_offset": offset
        }
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), params=params, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), params=params, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {})
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to retrieve changed disk areas for vm {vm_id}: {e}")
            return None

    def get_snapshot_cbt(self, snap_id, vm_id, disk_list=None, last_checkpoint_id=0):
        """
        Backs up cbt information for the specified vm.
        """
        get_disk_list = None
        if disk_list is None:
            log.info(f" disk info not provided, auto-retrieving for vm {vm_id}, snapshot {snap_id}")
            get_disk_list = self.get_disk_list(snap_id, vm_id)
            if not get_disk_list:
                log.error(f"Auto-retrieve disk list failed for vm {vm_id}, snapshot {snap_id} (self.get_disk_list returned None)")
                return None
        else:
            get_disk_list = disk_list
        log.info(f"get snap cbt disk list {get_disk_list} for vm {vm_id} and snapshot {snap_id}.")
        vm_changed_areas = {}
        for disk_id, disk_size in get_disk_list:
            disk_byte_size = disk_size * 1024 * 1024 * 1024
            offset = 0
            disk_changed_areas = []
            while offset < disk_byte_size:
                result = self.get_vm_disk_changed_areas(vm_id, disk_id, snap_id, last_checkpoint_id, offset)
                if result is None:
                    log.error(f"get_vm_disk_changed_areas failed to retrieve changed areas for vm {vm_id}, disk {disk_id}, snapshot {snap_id}.")
                    return None
                offset += result['length']
                disk_changed_areas.extend(result['changed_area'])
            vm_changed_areas[disk_id] = disk_changed_areas
        return vm_changed_areas

    def query_backup_resource(self, resource_id):
        """
        Queries the backup resource for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/backup-resources/{resource_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("status", None), response.json().get("data", {}).get("ca_cert", None), response.json().get("data", {}).get("remain_time", None)
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to query backup resource : {e}")
            return None

    def update_backup_resource(self, resource_id):
        """
        Updates the backup resource for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/backup-resources/{resource_id}"
        data = {
            "lock_time": 7200  # seconds
        }
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.put(url, headers=get_header(self._auth_info.token), json=data, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.put(url, headers=get_header(self._auth_info.token), json=data, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json()
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to update backup resource: {e}")
            return None

    def create_backup_resource(self, vm_id, resource_type="backup"):
        """
        Creates a backup resource for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/backup-resources"
        data = {
            "server_id": vm_id,
            "resource_type": resource_type.lower(),
            "lock_time": 7200 # seconds
        }
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.post(url, headers=get_header(self._auth_info.token), json=data, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None, None
                response = requests.post(url, headers=get_header(self._auth_info.token), json=data, verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            resource_id = response.json().get("data", {}).get("resource_id", None)
            task_id = response.json().get("data", {}).get("task_id", None)
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"resource for vm {vm_id} create successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to create backup resource for vm {vm_id}. Status: {status}")
                    return None, None
                else:
                    log.info(f"create backup resource in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)

            while True:
                status, ca_cert, remain_time = self.query_backup_resource(resource_id)
                if status == "running":
                    log.info(f"backup resource for vm {vm_id} created successfully.")
                    break
                elif status == "failure":
                    log.error(f"failed to create backup resource for vm {vm_id}. Status: {status}")
                    return None, None
                else:
                    log.info(f"backup resource creation in progress for vm {vm_id}")
                    time.sleep(5)
            return resource_id, ca_cert

        except requests.exceptions.RequestException as e:
            log.error(f"Failed to create backup resource for vm {vm_id}: {e}")
            return None

    def delete_backup_resource(self, resource_id):
        """
        Deletes the backup resource for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/backup-resources/{resource_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.delete(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.delete(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", None)
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"delete resource {resource_id} successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed delete resource {resource_id} . Status: {status}")
                    return None, None
                else:
                    log.info(f"delete resource {resource_id} . Progress: {progress}%")
                    time.sleep(5)
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to delete backup resource {resource_id}: {e}")
            return False

    def execute_backup(self, backup_resource, disk_id, copy_path, cbt_file):
        """
        Executes the backup operation for the specified backup resource.
        """
        vm_id = backup_resource.get("vm_id")
        snap_id = backup_resource.get("snap_id")
        cmd_arg = ["--host", self._auth_info.endpoint, "--port", str(self._auth_info.port), "--host_type", "SCP",
                   "--vmid", vm_id, "--snapid", snap_id, '--diskid', disk_id, '--backupfile', copy_path, '--changeareafile', cbt_file,
                   "--auth_type", "AK/SK", "--access_key", self._auth_info.ak,"--secret_key", self._auth_info.sk]
        cmd = ["sanfor_backup", "backup"] + cmd_arg
        log.info(f"backup cmd: {cmd}")

        try:
            result = subprocess.run(cmd, capture_output=True)
            if result.returncode != 0:
                log.error(f'sanfor_backup backup error: {result.returncode}!')
                log.error('sanfor_backup stdout:',
                          result.stdout.decode('utf-8'))
                log.error('sanfor_backup stderr:',
                          result.stderr.decode('utf-8'))
                raise Exception("sanfor_backup backup failed!")
            return True
        except Exception as ex:
            os.remove(copy_path)
            log.error(f"Backup execution failed for vm {vm_id}, disk {disk_id}: {ex}")
            log.error(f"Backup command: {' '.join(cmd)}")
            log.error(f"Backup copy path: {copy_path}")
            log.error(f"Backup cbt file: {cbt_file}")
            log.error(f"Backup resource: {backup_resource}")
            log.error(f"Error details: {ex}")
            return False

    def execute_restore(self, vm_id:str, disk_id:str, copy_path:str, cbt_file:str):
        """
        Executes the backup operation for the specified backup resource.
        """
        cmd_arg = ["--host", self._auth_info.endpoint, "--port", str(self._auth_info.port), "--host_type", "SCP",
                   "--vmid", vm_id, '--diskid', disk_id, '--backupfile', copy_path, '--changeareafile', cbt_file,
                   "--auth_type", "AK/SK", "--access_key", self._auth_info.ak,"--secret_key", self._auth_info.sk]

        cmd = ["sanfor_backup", "recover"] + cmd_arg
        log.info(f"restore cmd: {cmd}")

        try:
            result = subprocess.run(cmd, capture_output=True)
            if result.returncode != 0:
                log.error(f'sanfor_backup restore failed, err: {result.returncode}')
                log.error('sanfor_backup stdout:',
                          result.stdout.decode('utf-8'))
                log.error('sanfor_backup stderr:',
                          result.stderr.decode('utf-8'))
                raise Exception("sanfor_backup restore failed!")
            return True
        except Exception as ex:
            os.remove(copy_path)
            log.error(f"restore execution failed for vm {vm_id}, disk {disk_id}: {ex}")
            log.error(f"Failed restore command: {' '.join(cmd)}")
            log.error(f"Failed restore copy path: {copy_path}")
            log.error(f"Failed restore cbt file: {cbt_file}")
            log.error(f"Failed restore vm: {vm_id}, disk {disk_id}")
            log.error(f"Error details: {ex}")
            return False

    def delete_snapshot(self, vm_id, snap_id):
        """
        Deletes the specified snapshot for the given vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/snapshots/{snap_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.delete(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.delete(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"snapshot for vm {vm_id} delete successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to delete snapshot for vm {vm_id}. Status: {status}")
                    return None
                else:
                    log.info(f"snapshot delete in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"snapshot {snap_id} for vm {vm_id} deleted successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to delete snapshot {snap_id} for vm {vm_id}: {e}")
            return False

    def get_snapshot_info(self, vm_id, snap):
        """
        Retrieves the boot disk for the specified snapshot of a vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/snapshots/{snap}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {})
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to retrieve vm config for vm {vm_id} and snapshot {snap}: {e}")
            return None

    def get_snapshot_vmconf(self, vm_id, snap):
        snap_info = self.get_snapshot_info(vm_id, snap)
        if snap_info is None:
            log.error(f"Failed to retrieve vm config for vm {vm_id} and snapshot {snap}.")
            return None
        vm_conf = snap_info.get("vmconf",{})
        if vm_conf is None:
            log.error(f"no vn config found for vm {vm_id} and snapshot {snap}.")
            return None
        return vm_conf

    def get_snapshot_bootdisk(self, vm_id, snap):
        """
        Retrieves the boot disk for the specified snapshot of a vm.
        """
        snap_info = self.get_snapshot_info(vm_id, snap)
        if snap_info is None:
            log.error(f"Failed to retrieve vm config for vm {vm_id} and snapshot {snap}.")
            return None
        boot_disk = snap_info.get("vmconf",{}).get("hardware_option", {}).get("bios", {}).get("boot_disk", None)
        if boot_disk is None:
            log.error(f"No boot disk found in vm config for vm {vm_id} and snapshot {snap}.")
            return None
        return boot_disk

    def get_snapshot_checkpoint(self, vm_id, snap):
        """
        Retrieves the checkpoint ID for the specified snapshot of a vm.
        """
        snap_info = self.get_snapshot_info(vm_id, snap)
        if snap_info is None:
            log.error(f"Failed to retrieve vm config for vm {vm_id} and snapshot {snap}.")
            return None
        checkpoint_id = snap_info.get("checkpoint_id", None)
        if checkpoint_id is None:
            log.error(f"No checkpoint ID found in vm config for vm {vm_id} and snapshot {snap}.")
            return None
        return checkpoint_id

    def get_snapshot_time(self, vm_id, snap):
        """
        Retrieves the checkpoint ID for the specified snapshot of a vm.
        """
        snap_info = self.get_snapshot_info(vm_id, snap)
        if snap_info is None:
            log.error(f"Failed to retrieve vm config for vm {vm_id} and snapshot {snap}.")
            return None
        time = snap_info.get("created_at", None)
        if time is None:
            log.error(f"No checkpoint ID found in vm config for vm {vm_id} and snapshot {snap}.")
            return None
        return time

    def get_storage_az(self, storage_id):
        """
        Retrieves the checkpoint ID for the specified snapshot of a vm.
        """
        storage_infos, _ = self.list_all_storage()
        if storage_infos is None:
            log.error(f"Failed to get storage info.")
            return None
        for storage_info in storage_infos:
            if storage_info["id"] == storage_id:
                return storage_info["az_id"]
        return None

    def create_vm_with_config(self, vmconf):
        url = f"{self.base_url}/janus/20180725/servers/config"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.post(url, headers=get_header(self._auth_info.token), json=vmconf, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()
            task_id = response.json().get("data", {}).get("task_id", {})
            vm_id = response.json().get("data", {}).get("uuid", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"create vm {vm_id} successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to create vm {vm_id}. Status: {status}")
                    return None
                else:
                    log.info(f"create vm in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            return vm_id
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to retrieve vm config for vm {vm_id} : {e}")
            return None

    def delete_vm(self, vm_id):
        """
        Deletes the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            payload = {
                "force": 1
            }
            response = requests.delete(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.delete(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)

            response.raise_for_status()
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"vm {vm_id} delete successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to delete vm {vm_id}. Status: {status}")
                    return None
                else:
                    log.info(f"delete in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {vm_id} deleted successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to delete vm {vm_id}: {e}")
            return False

    def power_on_vm(self, vm_id):
        """
        power on the given vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/start"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            response = requests.post(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.post(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f" vm {vm_id} power on successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to power on vm {vm_id} . Status: {status}")
                    return None
                else:
                    log.info(f"power on in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {vm_id} power on successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to power on vm {vm_id}: {e}")
            return False

    def power_off_vm(self, vm_id):
        """
        power off the given vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/stop"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            payload = {
                "force": 1
            }
            response = requests.post(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.post(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f" vm {vm_id} power off successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to power off vm {vm_id} . Status: {status}")
                    return None
                else:
                    log.info(f"power off in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {vm_id} power off successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to power off vm {vm_id}: {e}")
            return False

    def get_max_free_storage_id(self, storage_tag_id):
        """
        According to the storage tag ID, return the ID of the storage with the largest free space.
        """
        max_size = 0
        cur_size = 0
        result_id = 0
        try:
            storage_infos, _ = self.list_all_storage()
            if storage_infos is None:
                return None
            for storage_info in storage_infos:
                if storage_info["storage_tag_id"] == storage_tag_id:
                    cur_size = storage_info["total_mb"] - storage_info["used_mb"]
                    if cur_size >= max_size:
                        max_size = cur_size
                        result_id = storage_info["id"]
            return result_id
        except Exception as e:
            log.exception(f"Failed to get storage id by tag {storage_tag_id}: {e}")
            return None

    def get_snapshot_list(self, vm_id):
        """
        Retrieves the boot disk for the specified snapshot of a vm.
        """
        url = f"{self.base_url}/janus/20190725/servers/{vm_id}/snapshots"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            response.raise_for_status()
            return response.json().get("data", {}).get("data", [])
        except requests.exceptions.RequestException as e:
            log.error(f"failed to get snaplist for vm {vm_id}: {e}")
            return None

    def get_vm_power_status(self, vm_id):
        """
        query vm power status.
        """
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None

            power_status = vm_info.get("status", None)
            if power_status is None:
                return None
            return power_status
        except requests.exceptions.RequestException as e:
            log.error(f"failed to update disk conf vm {vm_id}: {e}")
            return None

    def get_instant_vm(self, vm_id):
        """
        query vm instant status.
        """
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None

            instant_status = vm_info.get("instant_vm", "")
            if not instant_status:
                return None
            return instant_status
        except requests.exceptions.RequestException as e:
            log.error(f"failed to get instant status vm {vm_id}: {e}")
            return None


    def update_vm_disk(self, vm_id, disks:list):
        """
        add vm disk.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}"
        try:
            if not disks:
                log.info(f" disks conf is none , no need update vm {vm_id} disk conf.")
                return True

            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            payload = {
                "disks":disks
            }
            log.info(f"update new disk conf : {payload}")
            response = requests.put(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.put(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f" vm {vm_id} update disk conf successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to update disk conf vm {vm_id} . Status: {status}")
                    return False
                else:
                    log.info(f"update disk conf in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {vm_id} update disk conf successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to update disk conf vm {vm_id}: {e}")
            return False

    def add_vm_disk(self, vm_id, old_disks:list, new_disks:list):
        """
        add vm disk.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            existing_ids = {disk["id"] for disk in old_disks}
            whole_disks = copy.deepcopy(old_disks) if old_disks is not None else []
            new_disk_num = 0
            for new_disk in new_disks:
                new_disk_id = new_disk["targetDisk"]
                if new_disk_id not in existing_ids:
                    new_disk_conf = {
                        "preallocate": "off",
                        "is_old_disk": 0,
                        "size_mb": new_disk["targetDiskSize"],
                        "use_virtio": 1,
                        "type": "new_disk",
                        "id": new_disk_id
                    }
                    whole_disks.append(new_disk_conf)
                    existing_ids.add(new_disk_id)
                    new_disk_num += 1

            if new_disk_num == 0:
                log.info(f"no disk need add, origin disk : {old_disks}")
                return True, new_disk_num

            result = self.update_vm_disk(vm_id, whole_disks)
            if result is False:
                return False, 0
            return True, new_disk_num
        except requests.exceptions.RequestException as e:
            log.error(f"failed to update disk conf vm {vm_id}: {e}")
            return False, 0

    def get_storage_id(self, storage_name):
        """
        get storage id with name
        """
        url = f"{self.base_url}/janus/20180725/storages"
        params = {
            "name": storage_name
        }
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), params=params, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), params=params, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            storage = response.json().get("data", {}).get("data", [])
            if not storage:
                return None
            return response.json().get("data", {}).get("data", [])[0].get("id", None)
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to get storage {storage_name}: {e}")
            return None

    def add_nfs_storage(self, nfs_name, storage_ip:str, export_path:str, cluster_id:str):
        """
        add nfs storage.
        """
        url = f"{self.base_url}/janus/20180725/storages/attachnfs"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            payload = {
                "cluster_id": cluster_id,
                "nfs_datastore": {
                        "name": nfs_name,
                        "server": {
                        "ip_address": storage_ip,
                        "export_path": export_path
                    }
                }
            }
            log.info(f"add new nfs storage : {payload}")
            response = requests.post(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.post(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f" cluster {cluster_id} add nfs successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to add nfs cluster {cluster_id}. Status: {status}")
                    return False
                else:
                    log.info(f"add nfs in progress for cluster {cluster_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"cluster {cluster_id} add nfs successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to add nfs cluster {cluster_id}: {e}")
            return False
 
    def del_nfs_storage(self, storage_id:str, az_id:str):
        """
        add nfs storage.
        """
        url = f"{self.base_url}/janus/20180725/storages/{storage_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            payload = {
                "cluster_id": az_id,
                "is_enforced": True
            }
            log.info(f"add new nfs storage : {payload}")
            response = requests.delete(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.delete(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f" cluster {az_id} delete  nfs {storage_id} successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to delete nfs {storage_id} cluster {az_id} . Status: {status}")
                    return False
                else:
                    log.info(f"delete nfs {storage_id} in progress for cluster {az_id} . Progress: {progress}%")
                    time.sleep(5)
            log.info(f"cluster {az_id} delete nfs {storage_id} successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to delete nfs {storage_id} cluster {az_id} : {e}")
            return False

    def rebase_backing_file(self, new_vm_id:str, disks_list:list):
        """
        rebase disk file.
        """
        url = f"{self.base_url}/janus/20180725/servers/{new_vm_id}/rebase-backing-file"
        try:
            if not disks_list:
                log.info(f" disks is none , no need rebase.")
                return False
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            payload = {
                "disks":disks_list
            }
            log.info(f"rebase disk info : {payload}")
            response = requests.post(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.post(url, headers=get_header(self._auth_info.token), json=payload, verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    break
                elif status == "failure":
                    log.error(f"Failed to rebase vm {new_vm_id}. Status: {status}")
                    return False
                else:
                    log.info(f"rebase in progress for vm {new_vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {new_vm_id} rebase successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to rebase vm {new_vm_id} : {e}")
            return False

    def merge_backup_data(self, new_vm_id:str):
        """
        merge disk file.
        """
        url = f"{self.base_url}/janus/20180725/servers/{new_vm_id}/merge-backup-data"
        try:
            if not new_vm_id:
                log.info(f" new_vm_id is none , no need merge.")
                return False

            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}

            response = requests.post(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return False
                response = requests.post(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    break
                elif status == "failure":
                    log.error(f"Failed to merge vm {new_vm_id}. Status: {status}")
                    return False
                else:
                    log.info(f"merge in progress for vm {new_vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {new_vm_id} merge successfully.")
            return True
        except requests.exceptions.RequestException as e:
            log.error(f"failed to merge vm {new_vm_id} : {e}")
            return False

    def list_hosts_ips(self):
        """
        Lists all hosts from the Janus API.
        """
        try:
            hosts_list, total = self.list_all_hosts()
            ips_list = list()
            for host in hosts_list:
                ip = host.get("ip", None)
                if not ip:
                    ips_list.append(ip)
            return ips_list
        except requests.exceptions.RequestException as e:
            log.error(f"list all hosts API request failed: {e}")
            return None

    def get_cluster_id(self, az_id:str):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20190725/clusters?az_id={az_id}"
        try:
            if not self._auth_info.token:
                self._auth_info.token = self.get_auth_token()
            def get_header(token):
                return {"Authorization": f"Token {token}"}
            response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAUTH:
                self._auth_info.token = self.get_auth_token()
                if not self._auth_info.token:
                    log.error("Failed to get token.")
                    return None
                response = requests.get(url, headers=get_header(self._auth_info.token), verify=self.verify_ssl)

            response.raise_for_status()  # Raise exception for HTTP errors
            cluster = response.json().get("data", {}).get("data", [])[0]
            if not cluster:
                return None
            id = cluster.get("id", None)
            if not id:
                return None
            return id
        except requests.exceptions.RequestException as e:
            log.error(f"query cluster id API request failed: {e}")
            return None

    def get_vm_id(self, vm_name):
        """
        Lists all servers from the Janus API.
        """
        vm_list, total = self.list_all_vms()
        try:
            for vm_info in vm_list:
                name = vm_info.get("name", None)
                if name == vm_name:
                    return vm_info.get("id", None)
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"get vm id request failed: {e}")
            return None

    def get_max_free_storage_with_az(self, az_id):
        """
        According to the storage tag ID, return the ID of the storage with the largest free space.
        """
        max_size = 0
        cur_size = 0
        result_id = 0
        try:
            storage_infos, _ = self.list_all_storage()
            if storage_infos is None:
                return None
            for storage_info in storage_infos:
                if storage_info["az_id"] == az_id:
                    cur_size = storage_info["total_mb"] - storage_info["used_mb"]
                    if cur_size >= max_size:
                        max_size = cur_size
                        result_id = storage_info["id"]
            return result_id
        except Exception as e:
            log.exception(f"Failed to get storage id by az {az_id}: {e}")
            return None