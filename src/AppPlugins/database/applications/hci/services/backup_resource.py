import threading
from time import sleep
import time
import os
import json

from hci.comm.scp_client import SCPAPIClient
from hci.logger import log

class BackupResourceContext(object):
    """
    backup Resource,
    """
    def __init__(self, client:SCPAPIClient, server_id: str, resource_type: str = 'BACKUP') -> None:
        self._client = client
        self._server_id = server_id
        self._resource_type = resource_type
        self._backupresource_id = None
        self._monitor = None
        self._monitor_running = False
        self._ca_cert = None

    def create_monitor(self):
        # create monitor thread to update backup resource
        def update_backup_resource():
            while self._monitor_running:
                try:
                    status, ca_cert, remain_time = self._client.query_backup_resource(self._backupresource_id)
                    if remain_time is None:
                        log.error("remain_time attribute does not exist")
                        continue  # 继续监控而不是崩溃
                    if remain_time < 60:
                        self._client.update_backup_resource(self._backupresource_id)
                except Exception as e:
                    log.error(f"query or update {self._backupresource_id} error in monitor thread: {e}")
                sleep(5)
        self._monitor_running = True
        self._monitor = threading.Thread(target=update_backup_resource)
        self._monitor.start()

    def __enter__(self):
        try:
            self._backupresource_id, self._ca_cert = self._client.create_backup_resource(
                self._server_id, self._resource_type)
            self.create_monitor()
            log.info(f"Created backup resource {self._backupresource_id}")
            return self._ca_cert
        except Exception as e:
            log.error(f"Failed to create backup resource: {e}")
            # 发生异常时尝试清理
            self.__exit__(type(e), e, None)
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        # delete backup resource
        if self._monitor:
            log.info("stop backup resource monitor when context exit")
            self._monitor_running = False
            self._monitor.join(timeout=30.0)
            if self._monitor.is_alive():
                log.warning(f"{self._backupresource_id}-{self._server_id} Monitor thread did not terminate within timeout")
        if self._backupresource_id:
            try:
                self._client.delete_backup_resource(self._backupresource_id)
                log.info(f"delete backup resource {self._backupresource_id}")
            except Exception as e:
                log.error(f"Failed to delete backup resource: {e}")
        return False  # Do not suppress exceptions    

class SnapshotContext(object):
    """
    snapshot resource context
    """
    def __init__(self, client:SCPAPIClient, server_id: str, token) -> None:
        self._client = client
        self._server_id = server_id
        self._snap_id = None
        self._token = token

    def __enter__(self):
        snap_name = time.strftime("%Y-%m-%d %H-%M-%S", time.localtime())
        self._snap_id = self._client.create_snapshot_for_vm(
            self._server_id,
            f"Revault-backup-{snap_name}",
            f"Revault-backup",
            self._token)
        log.info(f"create snapshot {self._snap_id}")
        return self._snap_id

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._snap_id:
            result = self._client.delete_snapshot(self._server_id, self._snap_id)
        
            log.info(f"delete snapshot {self._snap_id} {result}")

