#
# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at
# http://mozilla.org/MPL/2.0/.
#
# Copyright (c) [2024] Huawei Technologies Co.,Ltd.
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
#

import configparser
import os
import platform
from ctypes import cdll, Structure, c_char_p, c_void_p, c_uint64, c_bool

from common.env_common import get_install_head_path
from common.util.exec_utils import exec_mkdir_cmd

if platform.system().lower() == "windows":
    _SCANNER_PATH = f"{get_install_head_path()}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/scantmp"
    _LOG_LEVEL_PATH = f"{get_install_head_path()}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/confhcpconf.ini"
else:
    _SCANNER_PATH = f"{get_install_head_path()}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/scantmp"
    _LOG_LEVEL_PATH = f"{get_install_head_path()}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/conf/hcpconf.ini"


def get_log_level():
    log_dict = {"DEBUG": 0, "INFO": 1, "WARNING": 2, "ERROR": 3, "CRITICAL": 4}
    if not os.path.isfile(_LOG_LEVEL_PATH):
        return log_dict.get("INFO")
    read_ini = configparser.ConfigParser()
    read_ini.read(_LOG_LEVEL_PATH)
    value = read_ini.get("General", "LogLevel")
    if int(value) < len(log_dict):
        return int(value)
    return log_dict.get("INFO")


class ScanStats():
    def __init__(self, open_dir_request_cnt, open_dir_time, total_dirs, total_files, total_size, total_failed_dirs,
                 total_failed_files, total_control_files, total_size_to_backup, total_dirs_to_backup,
                 total_files_to_backup):
        self.open_dir_request_cnt = open_dir_request_cnt
        self.open_dir_time = open_dir_time
        self.total_dirs = total_dirs
        self.total_files = total_files
        self.total_size = total_size
        self.total_failed_dirs = total_failed_dirs
        self.total_failed_files = total_failed_files
        self.total_control_files = total_control_files
        self.total_size_to_backup = total_size_to_backup
        self.total_dirs_to_backup = total_dirs_to_backup
        self.total_files_to_backup = total_files_to_backup

    def dict(self, by_alias=False):
        return {"openDirRequestCnt": self.open_dir_request_cnt,
                "openDirTime": self.open_dir_time,
                "totalDirs": self.total_dirs,
                "totalFiles": self.total_files,
                "totalSize": self.total_size,
                "totalFailedDirs": self.total_failed_dirs,
                "totalFailedFiles": self.total_failed_files,
                "totalControlFiles": self.total_control_files,
                "totalSizeToBackup": self.total_size_to_backup,
                "totalDirsToBackup": self.total_dirs_to_backup,
                "totalFilesToBackup": self.total_files_to_backup,

                }


class ScanConf(Structure):
    _fields_ = [
        ("jobId", c_char_p),
        ("metaPath", c_char_p),
        ("metaPathForCtrlFiles", c_char_p),
        ("enableProduce", c_bool)
    ]


class ScanStatS(Structure):
    _fields_ = [
        ("openDirRequestCnt", c_uint64),
        ("openDirTime", c_uint64),
        ("totalDirs", c_uint64),
        ("totalFiles", c_uint64),
        ("totalSize", c_uint64),
        ("totalFailedDirs", c_uint64),
        ("totalFailedFiles", c_uint64),
        ("totalControlFiles", c_uint64),
        ("totalSizeToBackup", c_uint64),
        ("totalDirsToBackup", c_uint64),
        ("totalFilesToBackup", c_uint64)
    ]


class Scanner(object):
    def __init__(self):
        if platform.system().lower() == "windows":
            lib_path = f"{get_install_head_path()}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/lib"
            self._scanner = cdll.LoadLibrary(os.path.join(lib_path, "FS_Scanner.dll"))
        elif platform.system().lower() == "aix":
            lib_path = f"{get_install_head_path()}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/lib"
            self._scanner = cdll.LoadLibrary(os.path.join(lib_path, "libScanner.a(libScanner.so)"))
        else:
            lib_path = f"{get_install_head_path()}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/lib"
            self._scanner = cdll.LoadLibrary(os.path.join(lib_path, "libScanner.so"))
        self._scanner.InitLog.argtypes = [c_char_p]
        log_path = os.getenv("GENERALDB_LOG_PATH")
        log_level = get_log_level()
        self._scanner.InitLog(log_path.encode(), log_level)
        self._instance = None

    def __del__(self):
        self.destroy()

    def create(self, job_id, meta_path, meta_path_for_ctrl_files, enable_produce=True):
        scan_conf = ScanConf(job_id.encode(), meta_path.encode(), meta_path_for_ctrl_files.encode(), enable_produce)
        self._scanner.CreateScannerInst.argtypes = [ScanConf]
        self._scanner.CreateScannerInst.restype = c_void_p
        self._instance = self._scanner.CreateScannerInst(scan_conf)

    def start(self, dir_path):
        self._scanner.StartScanner.argtypes = [c_void_p, c_char_p]
        self._scanner.StartScanner.restype = c_bool
        return self._scanner.StartScanner(self._instance, dir_path.encode())

    def start_scan_files(self, files):
        self._scanner.StartScannerBatch.argtypes = [c_void_p, c_char_p]
        self._scanner.StartScannerBatch.restype = c_bool
        files_str = str()
        for key in files:
            files_str += key
            if key != files[-1]:
                files_str += ";"
        return self._scanner.StartScannerBatch(self._instance, files_str.encode())

    def monitor(self, job_id):
        self._scanner.MonitorScanner.argtypes = [c_void_p, c_char_p]
        self._scanner.MonitorScanner.restype = c_bool
        return self._scanner.MonitorScanner(self._instance, job_id.encode())

    def get_stats(self):
        self._scanner.GetStatistics.argtypes = [c_void_p]
        self._scanner.GetStatistics.restype = ScanStatS
        scan_stats = self._scanner.GetStatistics(self._instance)
        stats = ScanStats(scan_stats.openDirRequestCnt,
                          scan_stats.openDirTime,
                          scan_stats.totalDirs,
                          scan_stats.totalFiles,
                          scan_stats.totalSize,
                          scan_stats.totalFailedDirs,
                          scan_stats.totalFailedFiles,
                          scan_stats.totalControlFiles,
                          scan_stats.totalSizeToBackup,
                          scan_stats.totalDirsToBackup,
                          scan_stats.totalFilesToBackup)
        return stats.dict(by_alias=True)

    def destroy(self):
        self._scanner.DestroyScannerInst.argtypes = [c_void_p]
        self._scanner.DestroyScannerInst(self._instance)


def scan_dir_size(job_id, dirs):
    """
    return unit is kb
    """
    scanner = Scanner()
    meta_path = os.path.realpath(os.path.join(_SCANNER_PATH, job_id, "meta"))
    meta_ctl_path = os.path.realpath(os.path.join(_SCANNER_PATH, job_id, "meta_ctl"))

    if not os.path.exists(_SCANNER_PATH):
        exec_mkdir_cmd(_SCANNER_PATH)
    if not os.path.exists(meta_path):
        exec_mkdir_cmd(meta_path)
    if not os.path.exists(meta_ctl_path):
        exec_mkdir_cmd(meta_ctl_path)
    scanner.create(job_id, meta_path, meta_ctl_path, False)
    if not scanner.start(dirs):
        return False, 0
    if not scanner.monitor(job_id):
        return False, 0
    stats = scanner.get_stats()
    if stats.get("totalSize", 0) != 0:
        size = int(stats.get("totalSize", 0) / 1024)
    else:
        size = 0
    return True, size
