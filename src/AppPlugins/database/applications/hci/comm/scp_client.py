import os
import requests
import time
import subprocess
import json
import copy
import math
import datetime
from requests import auth
import hashlib
import uuid
from urllib.parse import urlparse

from common.common_models import QueryClusterResponse
from hci.comm.utils import encrypt_with_modulus
from hci.logger import log, vddk_log
from hci.comm.struct import ScpAuthentication, SCP_RetryTimes, ScpHttpErro
from hci.comm.ec_signer import Ec2Signer


class EC2RequestAuth(auth.AuthBase):

    def __init__(self, access_key, secret_key, region, service):
        self.access_key = access_key
        self.secret_key = secret_key
        self.region = region
        self.service = service

    def __call__(self, r, *args, **kwargs):
        ec2_headers = self.get_ec2_request_headers_handler(r)
        r.headers.update(ec2_headers)
        return r

    def get_ec2_request_headers_handler(self, r):
        return self.get_ec2_request_headers(r=r,
                                            access_key=self.access_key,
                                            secret_key=self.secret_key)

    def get_ec2_request_headers(self, r, access_key, secret_key):
        """EC2 Sign Headers
        :param r: request
        :param access_key: AK
        :param secret_key: SK
        :return: EC2 sign header, e.g
        {
            'Authorization': 'AWS4-HMAC-SHA256 Credential={AK}/20210105/cn-south-1/sdk/aws4_request, '
                             'SignedHeaders=path;x-amz-date, '
                             'Signature=fff5b016763f84b5feb10d84296da4251b919c2e10e703a79dfea2a1fe1f151d',
            'x-amz-date': '20210105T112300Z'
        }
        """
        signer = Ec2Signer(secret_key)
        algorithm = 'AWS4-HMAC-SHA256'
        t = datetime.datetime.utcnow()
        amzdate = t.strftime('%Y%m%dT%H%M%SZ')
        datestamp = t.strftime('%Y%m%d')
        headers = r.headers.copy()
        # Note：now do not support signing with host
        signed_headers = 'cookie;x-amz-date'
        credential_scope = '/'.join([
            datestamp, self.region, self.service, 'aws4_request'
        ])
        authorization_header = '{} Credential={}/{}, SignedHeaders={}'.format(
            algorithm, access_key, credential_scope, signed_headers)
        headers.update({
            'Authorization': authorization_header,
            'X-Amz-Date': amzdate
        })
        _, host, path, _, _, _ = urlparse(r.url)
        body = r.body or ''
        if isinstance(body, str):
            body_bytes = body.encode('utf-8')
        else:
            body_bytes = body

        body_hash = hashlib.sha256(body_bytes).hexdigest()
        credentials = {
            'params': {},
            'verb': r.method,
            'host': host,
            'path': path,
            'headers': headers,
            'body_hash': body_hash
        }
        signature = signer.generate(credentials)
        authorization_header += ', Signature=%s' % signature
        headers.update({
            'Authorization': authorization_header
        })
        return headers

class SCPAPIClient:
    def __init__(self, pid, auth_info: ScpAuthentication):
        self.pid = pid
        self._auth_info = auth_info
        self.base_url = f"https://{self._auth_info.endpoint}:{self._auth_info.port}"
        self.verify_ssl = False
        self._request_headers = {"Content-Type": "application/json"}
        self._cookies = {"aCMPAuthToken": uuid.uuid4().hex}
        self.ec2_auth = EC2RequestAuth(
            access_key=auth_info.ak,
            secret_key=auth_info.sk,
            region='',
            service=''
        )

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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get public key: {e}. Response: {error_details}")
            return None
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get auth token: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.exception(f"get auth token request failed: {e}")
            return None

    def do_query_cluster(self):
        """
        查询集群信息
        """
        url = f"{self.base_url}/janus/20180725/platform"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when query cluster: {e}. Response: {error_details}")
            return None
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
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all vms: {e}. Response: {error_details}")
            return None, 0
        except requests.exceptions.RequestException as e:
            log.error(f"list all servers API request failed: {e}")
            return None, 0

    def list_vm_info(self, vm_id):
        """
        Lists all servers from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {})
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list vm {vm_id}: {e}. Response: {error_details}")
            return None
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
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all host: {e}. Response: {error_details}")
            return None, 0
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
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", None), response.json().get("data", {}).get("total_size", None)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all az: {e}. Response: {error_details}")
            return None, 0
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
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all storage: {e}. Response: {error_details}")
            return None, 0
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None, 0

    def list_all_storage_tags(self, az_id):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/storages/tags?az_id={az_id}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()
            return response.json().get("data", [])
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all tag: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None

    def list_all_bvswitch(self, page_no=0, page_size=0):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/classic-bvswitches?page_num={page_no}&page_size={page_size}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all bvswitch: {e}. Response: {error_details}")
            return None, 0
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None, 0

    def list_all_dvswitch(self, page_no=0, page_size=0):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/classic-dvswitches?page_num={page_no}&page_size={page_size}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()
            return response.json().get("data", {}).get("data", []), response.json().get("data", {}).get("total_size", 0)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all bvswitch: {e}. Response: {error_details}")
            return None, 0
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None, 0

    def query_task_status(self, task_id):
        """
        Queries the status of a task by its ID.
        """
        url = f"{self.base_url}/janus/20180725/tasks/{task_id}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {}).get("status"), response.json().get("data", {}).get("progress", 0)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when query task {task_id}: {e}. Response: {error_details}")
            return "failure", 0
        except requests.exceptions.RequestException as e:
            log.error(f"create snapshot for vm API request failed: {e}")
            return "failure", 0

    def create_snapshot_for_vm(self, vm_id, name, description):
        """
        Creates a snapshot for the specified vm.
        """
        url = f"{self.base_url}/janus/20210725/servers/{vm_id}/snapshots"
        try:
            payload = {
                "name": name, 
                "description": description
            }
            response = requests.post(url, json=payload, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when create vm {vm_id} snapshot {name}: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"create snapshot for vm API request failed: {e}")
            return None

    def update_cbt(self, vm_id, cbt_status):
        """
        Opens cbt for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/cbt/status"
        try:
            payload = {"action": cbt_status}
            response = requests.put(url, json=payload, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"cbt for vm {vm_id} update {cbt_status} successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to update cbt {cbt_status} for vm {vm_id}. Status: {status}")
                    return False
                else:
                    log.info(f"update cbt {cbt_status} in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"cbt update {cbt_status} successfully for vm {vm_id}.")
            return True
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when update vm {vm_id} cbt {cbt_status}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to reset cbt for vm {vm_id}: {e}")
            return False

    def query_cbt_status(self, vm_id):
        """
        Queries the cbt status for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/cbt/status"
        try:
            is_reset = False
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            if response.status_code == ScpHttpErro.HTTP_UNAVAILABLE:
                if self.update_cbt(vm_id, "reset") is True:
                    is_reset = True
                    response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()
            return response.json().get("data", {}).get("is_enabled", False), is_reset
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when query vm {vm_id} cbt status: {e}. Response: {error_details}")
            return None, False
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to query cbt for vm {vm_id}: {e}")
            return None, False

    def get_disk_list(self, snap_id, vm_id):
        """
        Retrieves the list of disks for the specified snapshot and vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/snapshots/{snap_id}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get vm {vm_id} snap {snap_id} disk list: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"get disk list failed to retrieve disk list for vm {vm_id} and snapshot {snap_id}: {e}")
            return None

    def get_vm_disk_size(self, vm_id, snap_id, disk_id):
        """
        Retrieves the size of the specified disk for the given vm and snapshot.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/snapshots/{snap_id}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            diskinfo_list = response.json().get("data", {}).get("vmconf", {}).get("hardware_option", {}).get("disks", [])
            for disk in diskinfo_list:
                if disk.get("device_id") == disk_id:
                    return disk.get("size_gb", 0)
            return 0
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get vm {vm_id} snap {snap_id} disk {disk_id} disk size: {e}. Response: {error_details}")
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
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, params=params, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {})
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get vm {vm_id} disk {disk_id} snap {snap_id} checkpoint {checkpoint_id} cbt: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to retrieve changed disk areas for vm {vm_id}: {e}")
            return None

    def get_snapshot_cbt(self, snap_id, vm_id, disk_list, last_checkpoint_id=0):
        """
        Backs up cbt information for the specified vm.
        """
        get_disk_list = None
        if not disk_list:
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
        max_retries = 3
        for i in range(max_retries):
            url = f"{self.base_url}/janus/20180725/backup-resources/{resource_id}"
            try:
                response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
                response.raise_for_status()  # Raise exception for HTTP errors
                return response.json().get("data", {}).get("status", None), response.json().get("data", {}).get("ca_cert", None), response.json().get("data", {}).get("remain_time", None)
            except requests.exceptions.HTTPError as e:
                if response.status_code in (ScpHttpErro.HTTP_UNAVAILABLE, ScpHttpErro.HTTP_INTERNAL_ERROR):
                    error_details = response.text if response.content else "No details"
                    log.info(f"can not get resource when get backupresource {i} times {resource_id}: {e}. Response: {error_details}, retry")
                    time.sleep(5)
                    continue
                else:
                    error_details = response.text if response.content else "No details"
                    log.error(f"HTTP error when get backupresource {resource_id}: {e}. Response: {error_details}")
                    return None, None, None
            except requests.exceptions.RequestException as e:
                log.error(f"Failed to query backup resource : {e}")
                return None, None, None
        log.error(f"Failed to query backup resource : {resource_id}")
        return None, None, None 

    def update_backup_resource(self, resource_id):
        """
        Updates the backup resource for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/backup-resources/{resource_id}"
        data = {
            "lock_time": 7200  # seconds
        }
        try:
            response = requests.put(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=data, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json()
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when update resource {resource_id}: {e}. Response: {error_details}")
            return None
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
            response = requests.post(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=data, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            resource_id = response.json().get("data", {}).get("resource_id", None)
            task_id = response.json().get("data", {}).get("task_id", None)
            log.info(f"resource for vm {vm_id} creating, resource: {resource_id}, resource task {task_id}.")
            if not resource_id or not task_id:
                log.error(f"failed to create backup resource for vm {vm_id}. task: {task_id}, resource: {resource_id}")
                return None, None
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
                if not status and not ca_cert and not remain_time:
                    log.error(f"backup resource query failed , when create backup resource")
                    return None, None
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when create backup resource for vm {vm_id}: {e}. Response: {error_details}")
            return None, None
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to create backup resource for vm {vm_id}: {e}")
            return None, None

    def delete_backup_resource(self, resource_id):
        """
        Deletes the backup resource for the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/backup-resources/{resource_id}"
        try:
            response = requests.delete(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when delete backup resource {resource_id}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to delete backup resource {resource_id}: {e}")
            return False

    def execute_backup(self, backup_resource, disk_id, copy_path, cbt_file):
        """
        Executes the backup operation for the specified backup resource.
        """
        vm_id = backup_resource.get("vm_id")
        snap_id = backup_resource.get("snap_id")
        PATH = os.getenv("GENERALDB_LOG_PATH", "/opt/DataBackup/ProtectClient/ProtectClient-E/slog/GeneralDBPlugin/log")
        vddk_log.info(f"start exec backup {vm_id} {snap_id} {disk_id}")
        sanfor_log_file = f"{PATH}/sanfor_vddk.log"
        cmd_arg = ["--host", self._auth_info.endpoint, "--port", str(self._auth_info.port), "--host_type", "SCP",
                   "--vmid", vm_id, "--snapid", snap_id, '--diskid', disk_id, '--backupfile', copy_path, '--changeareafile', cbt_file,
                   "--auth_type", "AK/SK", "--access_key", self._auth_info.ak,"--secret_key", self._auth_info.sk]
        cmd_base = ["sanfor_backup", "backup"] + cmd_arg 
        cmd_str = " ".join(cmd_base)
        full_cmd_str = f"{cmd_str} >> {sanfor_log_file} 2>&1"
        log.info(f"backup cmd: {full_cmd_str}")

        try:
            result = subprocess.run(full_cmd_str, capture_output=True, shell=True)
            if result.returncode != 0:
                log.error(f'sanfor_backup backup error: {result.returncode}!')
                log.error('sanfor_backup stdout:',
                          result.stdout.decode('utf-8'))
                log.error('sanfor_backup stderr:',
                          result.stderr.decode('utf-8'))
                vddk_log.error(f"failed exec backup {vm_id} {snap_id} {disk_id}")
                raise Exception(f"sanfor_backup backup vm {vm_id} snap {snap_id} disk {disk_id} failed,")
            vddk_log.info(f"succeed exec backup {vm_id} {snap_id} {disk_id}")
            return True
        except Exception as ex:
            os.remove(copy_path)
            log.error(f"Backup execution failed for vm {vm_id}, disk {disk_id}: {ex}")
            log.error(f"Backup command: {full_cmd_str}")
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
            response = requests.delete(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when delete vm {vm_id} snapshot {snap_id}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to delete snapshot {snap_id} for vm {vm_id}: {e}")
            return False

    def get_snapshot_info(self, vm_id, snap):
        """
        Retrieves the boot disk for the specified snapshot of a vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/snapshots/{snap}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            return response.json().get("data", {})
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get vm {vm_id} snap {snap} info: {e}. Response: {error_details}")
            return None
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
            response = requests.post(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=vmconf, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when create vm with config {vmconf}: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to retrieve vm config for vm {vm_id} : {e}")
            return None

    def delete_vm(self, vm_id):
        """
        Deletes the specified vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}"
        try:
            payload = {
                "force": 1
            }
            response = requests.delete(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=payload, verify=self.verify_ssl)
            response.raise_for_status()
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f"vm {vm_id} delete successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to delete vm {vm_id}. Status: {status}")
                    return False
                else:
                    log.info(f"delete in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {vm_id} deleted successfully.")
            return True
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when delete vm {vm_id}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"failed to delete vm {vm_id}: {e}")
            return False

    def power_on_vm(self, vm_id):
        """
        power on the given vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/start"
        try:
            response = requests.post(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f" vm {vm_id} power on successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to power on vm {vm_id} . Status: {status}")
                    return False
                else:
                    log.info(f"power on in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {vm_id} power on successfully.")
            return True
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get power on vm {vm_id}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"failed to power on vm {vm_id}: {e}")
            return False

    def power_off_vm(self, vm_id):
        """
        power off the given vm.
        """
        url = f"{self.base_url}/janus/20180725/servers/{vm_id}/stop"
        try:
            payload = {
                "force": 1
            }
            response = requests.post(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=payload, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            task_id = response.json().get("data", {}).get("task_id", {})
            while True:
                status, progress = self.query_task_status(task_id)
                if status == "finish" and progress == 100:
                    log.info(f" vm {vm_id} power off successfully.")
                    break
                elif status == "failure":
                    log.error(f"Failed to power off vm {vm_id} . Status: {status}")
                    return False
                else:
                    log.info(f"power off in progress for vm {vm_id}. Progress: {progress}%")
                    time.sleep(5)
            log.info(f"vm {vm_id} power off successfully.")
            return True
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when power off vm {vm_id}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"failed to power off vm {vm_id}: {e}")
            return False

    def get_max_free_storage_id(self, storage_tag_id, az_id):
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
                if az_id == storage_info["az_id"] and storage_info["storage_tag_id"] == storage_tag_id and storage_info["status"] in ["normal", "ok"] and storage_info["type"] not in ["nfs", "cifs", "samba_share"]:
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
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()
            return response.json().get("data", {}).get("data", [])
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get vm {vm_id} snapshot list token: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"failed to get snaplist for vm {vm_id}: {e}")
            return None

    def get_vm_power_status(self, vm_id):
        """
        query vm power status.
        """
        try:
            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None
            power_status = vm_info.get("status", None)
            if power_status is None:
                return None
            return power_status
        except Exception as e:
            log.error(f"failed to update disk conf vm {vm_id}: {e}")
            return None

    def get_instant_vm(self, vm_id):
        """
        query vm instant status.
        """
        try:
            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None
            instant_status = vm_info.get("instant_vm", "")
            if not instant_status:
                return None
            return instant_status
        except Exception as e:
            log.error(f"failed to get instant status vm {vm_id}: {e}")
            return None

    def get_vm_encrypted(self, vm_id):
        """
        query vm instant status.
        """
        try:
            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None
            encrypt_status = vm_info.get("encrypted", 0)
            if encrypt_status == 0:
                return False
            return True
        except Exception as e:
            log.error(f"failed to get encrypted status vm {vm_id}: {e}")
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
            payload = {
                "disks":disks
            }
            log.info(f"update new disk conf : {payload}")
            response = requests.put(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=payload, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when update vm {vm_id} disks {disks}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"failed to update disk conf vm {vm_id}: {e}")
            return False

    def add_vm_disk(self, vm_id, old_disks:list, new_disks:list):
        """
        add vm disk.
        """
        try:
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
        except Exception as e:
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
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, params=params, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            storage = response.json().get("data", {}).get("data", [])
            if not storage:
                return None
            return response.json().get("data", {}).get("data", [])[0].get("id", None)
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get storage {storage_name}: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to get storage {storage_name}: {e}")
            return None

    def get_storage_info(self, storage_id):
        """
        get storage info with id
        """
        url = f"{self.base_url}/janus/20180725/storages"
        params = {
            "id": storage_id
        }
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, params=params, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            storage = response.json().get("data", {}).get("data", [])
            if not storage:
                return None
            return response.json().get("data", {}).get("data", [])[0]
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get storage {storage_id}: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to get storage {storage_id}: {e}")
            return None

    def add_nfs_storage(self, nfs_name, storage_ip:str, export_path:str, cluster_id:str):
        """
        add nfs storage.
        """
        url = f"{self.base_url}/janus/20180725/storages/attachnfs"
        try:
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
            response = requests.post(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=payload, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when add storage {nfs_name}:{storage_ip} {export_path} in cluster {cluster_id}: {e}. Response: {error_details}")
            return False
        except requests.exceptions.RequestException as e:
            log.error(f"failed to add nfs cluster {cluster_id}: {e}")
            return False
 
    def del_nfs_storage(self, storage_id:str, az_id:str):
        """
        del nfs storage.
        """
        url = f"{self.base_url}/janus/20180725/storages/{storage_id}"
        try:
            payload = {
                "cluster_id": az_id,
                "is_enforced": True
            }
            log.info(f"del new nfs storage : {payload}")
            response = requests.delete(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=payload, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when deleting nfs {storage_id}: {e}. Response: {error_details}")
            return False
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
            payload = {
                "disks":disks_list
            }
            log.info(f"rebase disk info : {payload}")
            response = requests.post(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, json=payload, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when rebase vm {new_vm_id} {disks_list}: {e}. Response: {error_details}")
            return False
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
            response = requests.post(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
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
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when merge vm {new_vm_id} backup data: {e}. Response: {error_details}")
            return False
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
        except Exception as e:
            log.error(f"list all hosts API request failed: {e}")
            return None

    def get_cluster_id(self, az_id:str):
        """
        Queries the storage information from the Janus API.
        """
        url = f"{self.base_url}/janus/20190725/clusters?az_id={az_id}"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            cluster = response.json().get("data", {}).get("data", [])[0]
            if not cluster:
                return None
            id = cluster.get("id", None)
            if not id:
                return None
            return id
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when get az {az_id} cluster id: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"query cluster id API request failed: {e}")
            return None

    def get_vm_id(self, vm_name, vm_az):
        """
        Lists all servers from the Janus API.
        """
        try:
            cur = 0
            start_page_no = 0
            page_size = 200
            vm_list, total = self.list_all_vms(start_page_no, page_size)
            page_total = math.ceil(total / page_size)
            log.info(f"page_total  {page_total}, total vm {total}")

            while cur < page_total:
                for vm_info in vm_list:
                    name = vm_info.get("name", None)
                    az_id = vm_info.get("az_id", None)
                    if name == vm_name and vm_az == az_id:
                        return vm_info.get("id", None)
                cur += 1
                vm_list, total = self.list_all_vms(cur, page_size)
            log.info(f" vm {vm_name} in az {vm_az} not found")
            return None
        except Exception as e:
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
                if storage_info["az_id"] == az_id and storage_info["status"] in ["normal", "ok"] and storage_info["type"] not in ["nfs", "cifs", "samba_share"]:
                    cur_size = storage_info["total_mb"] - storage_info["used_mb"]
                    if cur_size >= max_size:
                        max_size = cur_size
                        result_id = storage_info["id"]
            return result_id
        except Exception as e:
            log.exception(f"Failed to get storage id by az {az_id}: {e}")
            return None

    def get_vm_storage_id(self, vm_id):
        try:
            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None
            storage_id = vm_info.get("storage_location", None)
            storage_name = vm_info.get("storage_name", None)
            if not storage_id:
                return None, None
            return storage_id, storage_name
        except Exception as e:
            log.error(f"failed to update disk conf vm {vm_id}: {e}")
            return None, None

    def is_storage_available_capacity(self, storage_id, threshold):
        try:
            storage_info = self.get_storage_info(storage_id)
            if not storage_info:
                return None
            tot_mb = storage_info.get("total_mb", 0)
            ava_cap_mb = storage_info.get("total_mb", 0) - storage_info.get("used_mb", 0)
            thres_hold_mb = threshold * tot_mb / 100
            if ava_cap_mb > thres_hold_mb:
                return True
            return False
        except Exception as e:
            log.error(f"failed to compute storage {storage_id} cap: {e}")
            return False
        
    def get_group_name(self, group_id, az_id):
        """
        Queries the group name from the Janus API.
        """
        url = f"{self.base_url}/janus/20180725/server-groups"
        try:
            response = requests.get(url, headers=self._request_headers, auth=self.ec2_auth, cookies=self._cookies, verify=self.verify_ssl)
            response.raise_for_status()  # Raise exception for HTTP errors
            group_list = response.json().get("data", {}).get("data", [])
            for group in group_list:
                grp_id = group.get("id", "")
                grp_az_id = group.get("az_id", "")
                if not grp_id:
                    continue
                if grp_id == group_id and az_id == grp_az_id:
                    return group.get("name", None)
            return None
        except requests.exceptions.HTTPError as e:
            error_details = response.text if response.content else "No details"
            log.error(f"HTTP error when list all storage: {e}. Response: {error_details}")
            return None
        except requests.exceptions.RequestException as e:
            log.error(f"query storage cluster API request failed: {e}")
            return None

    def get_disk_type(self, vm_id, disk_id):
        try:
            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None
            disks_list = vm_info.get("disks", [])
            if not disks_list:
                log.error(f"get vm {vm_id} disk {disk_id} type error, disks is none ")
                return None
            for disk in disks_list:
                if disk["id"] == disk_id:
                    return disk["type"]
        except Exception as e:
            log.error(f"failed to get vm {vm_id} disk {disk_id} type ")
            return None

    def disk_support_backup(self, vm_id, disk_support_types:list):
        try:
            vm_info = self.list_vm_info(vm_id)
            if not vm_info:
                return None
            disks_list = vm_info.get("disks", [])
            if not disks_list:
                log.error(f"get vm {vm_id} error, disks is none ")
                return None
            for disk in disks_list:
                if disk["type"] not in disk_support_types:
                    return False
            return True
        except Exception as e:
            log.error(f"failed to get vm {vm_id} disk support condition ")
            return False