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

from typing import Optional

from common.const import ExecuteResultEnum
from common.const import ReportDBLabel
from common.const import RpcToolInterface
from common.schemas.thrift_base_data_type import ActionResult, SubJob, Copy, RepositoryDataType, CopyDataTypeEnum
from common.schemas.thrift_framework import SubJobStatus, SubJobDetails, LogDetail, DBLogLevel, ReportCopyInfo
from common.schemas.thrift_plugin import BackupJob
from saporacle.comm.common_util import rpctool_api, logger_watched
from saporacle.comm.constants import SAPOracleJobLabel, SAPOracleErrorCode
from saporacle.comm.logger import logger
from saporacle.comm.saporacle_exception import SAPOracleException
from saporacle.comm.datamodels import BackintParam, LogCopyExtend
from saporacle.backup.log_backup_saporacle import LogBackupSAPOracle
from saporacle.comm.repository import Repository
from saporacle.backup.saporacle_backup_service import SAPOracleBackupService


class SAPOracleLogBackupService(SAPOracleBackupService):

    def __init__(self, pid: str, saporacle: LogBackupSAPOracle, repository: Optional[Repository]) -> None:
        super().__init__(pid, saporacle, repository)

    def backup_prerequisite(self, backup_job: BackupJob) -> None:
        try:
            self._saporacle.all_brtools_exist()
            not self._saporacle.is_backint_installed() and self._saporacle.install_backint()
            self._saporacle.login()
        except SAPOracleException as e:
            logger.error(f"Backup prerequisite job failed. {e}")
            log_detail = LogDetail(logInfo=ReportDBLabel.PRE_REQUISIT_FAILED,
                                   logDetail=e.err_code, logDetailParam=e.parameters, logLevel=DBLogLevel.ERROR)
            job_details = SubJobDetails(taskId=backup_job.job_id, taskStatus=SubJobStatus.FAILED,
                                        logDetail=[log_detail])
            rpctool_api(self._pid, RpcToolInterface.REPORT_JOB_DETAIL, job_details.dict(by_alias=True))
            return
        logger.info("Backup prerequisite job succeeded.")
        job_details = SubJobDetails(taskId=backup_job.job_id, taskStatus=SubJobStatus.COMPLETED)
        rpctool_api(self._pid, RpcToolInterface.REPORT_JOB_DETAIL, job_details.dict(by_alias=True))

    def pause_job(self, backup_job: BackupJob, sub_job: SubJob) -> ActionResult:
        try:
            self._saporacle.terminate_brarchive()
        except SAPOracleException as e:
            logger.error(f"Pause backup failed. {e}")
            return ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR, bodyErr=e.err_code, bodyErrParams=e.parameters)
        logger.info("Pause backup succeeded.")
        return ActionResult(code=ExecuteResultEnum.SUCCESS)

    """自定义备份子任务"""

    def prepare_sub_job(self, backup_job: BackupJob, sub_job: SubJob) -> None:
        channel = min(int(backup_job.extend_info.get("channel_number")), self._saporacle.cpu_count()) \
            if backup_job.extend_info.get("channel_number") else 1
        logger.info(f"Log backup running. Backup channel_number is {backup_job.extend_info.get('channel_number')}, "
                    f"cpu_count is {self._saporacle.cpu_count()}, channel is {channel}.")
        backint_param = BackintParam(pid=self._pid, data_path=self._repository.data_paths[0], parallel=channel)
        self._saporacle.write_backint_param_file(backint_param.dict(by_alias=True))
        self._repository.make_data_dirs()
        self._saporacle.archive_current_redolog()
        logger.info("Prepare sub job succeeded.")
        log_detail = LogDetail(logInfo=ReportDBLabel.SUB_JOB_SUCCESS, logInfoParam=[sub_job.sub_job_id],
                               logLevel=DBLogLevel.INFO)
        job_details = SubJobDetails(taskId=backup_job.job_id, subTaskId=sub_job.sub_job_id,
                                    taskStatus=SubJobStatus.COMPLETED, logDetail=[log_detail])
        rpctool_api(self._pid, RpcToolInterface.REPORT_JOB_DETAIL, job_details.dict(by_alias=True))

    @logger_watched(2)
    def backup_sub_job(self, backup_job: BackupJob, sub_job: SubJob) -> None:
        try:
            for trans, total in self._saporacle.run_brarchive(self._cs_mode(backup_job)):
                logger.info(f"Log backup running. {trans} MB / {total} MB")
                log_detail = LogDetail(logInfo=SAPOracleJobLabel.BACKUP_RUNNING_LABEL, logLevel=DBLogLevel.INFO,
                                       logInfoParam=[self._saporacle.host_name(), f"{total:.2f} MB", f"{trans:.2f} MB"])
                job_details = SubJobDetails(taskId=backup_job.job_id, subTaskId=sub_job.sub_job_id,
                                            taskStatus=SubJobStatus.RUNNING, logDetail=[log_detail])
                rpctool_api(self._pid, RpcToolInterface.REPORT_JOB_DETAIL, job_details.dict(by_alias=True))
            self._report_copy_info(backup_job, sub_job)
        except SAPOracleException as e:
            logger.error("Log backup failed.")
            log_detail = LogDetail(logInfo=ReportDBLabel.SUB_JOB_FALIED, logInfoParam=[sub_job.sub_job_id],
                                   logDetail=e.err_code, logDetailParam=e.parameters, logLevel=DBLogLevel.ERROR)
            job_details = SubJobDetails(taskId=backup_job.job_id, subTaskId=sub_job.sub_job_id,
                                        taskStatus=SubJobStatus.FAILED, logDetail=[log_detail])
            rpctool_api(self._pid, RpcToolInterface.REPORT_JOB_DETAIL, job_details.dict(by_alias=True))
            return
        logger.info("Log backup succeeded.")
        log_detail = LogDetail(logInfo=ReportDBLabel.SUB_JOB_SUCCESS, logInfoParam=[sub_job.sub_job_id],
                               logLevel=DBLogLevel.INFO)
        job_details = SubJobDetails(taskId=backup_job.job_id, subTaskId=sub_job.sub_job_id,
                                    dataSize=total * 1024, taskStatus=SubJobStatus.COMPLETED, logDetail=[log_detail])
        rpctool_api(self._pid, RpcToolInterface.REPORT_JOB_DETAIL, job_details.dict(by_alias=True))

    """private"""

    def _report_copy_info(self, backup_job: BackupJob, sub_job: SubJob) -> None:
        """
        :raise SAPOracleException:
        """
        repos = [r for r in backup_job.repositories if r.repository_type == RepositoryDataType.LOG_REPOSITORY]
        # UBC 框架问题 remotePath 需要插件侧再拼接
        [setattr(repo, "remote_path", f"{repo.remote_path}/{backup_job.copies[0].id}") for repo in repos]
        # 不连续的 时间轴 仅取最后一段
        origin_scnline = self._saporacle.merged_brarchive_scnlines()[-1]
        origin_timeline = list(map(self._saporacle.log_scn_to_timestamp, origin_scnline))
        timeline = self._count_restorable_timeline(origin_scnline, origin_timeline, backup_job)
        extend = LogCopyExtend(backupTime=timeline[1], beginTime=timeline[0], endTime=timeline[1],
                               beginScn=origin_scnline[0], endScn=origin_scnline[1],
                               associatedCopies=[], logDirName="")
        _copy = Copy(repositories=repos, timestamp=timeline[1], extendInfo=extend.dict(by_alias=True))
        copy_info = ReportCopyInfo(jobId=backup_job.job_id, copy=_copy)
        rpctool_api(self._pid, RpcToolInterface.REPORT_COPY_INFO, copy_info.dict(by_alias=True))

    def _cs_mode(self, backup_job: BackupJob) -> bool:
        """
        判断是否要启用 brarchive cs 模式。
        :raise SAPOracleException:
        """
        types = [CopyDataTypeEnum.FULL_COPY, CopyDataTypeEnum.LOG_COPY]
        prev_copy = self._query_previous_copy(backup_job.protect_object, types, backup_job.copies[0].id)
        if not prev_copy:
            logger.error(f"No previous copy. {types}")
            raise SAPOracleException(SAPOracleErrorCode.UNKNOWN_ERROR)
        prev_scn = prev_copy.extend_info.get("backupScn") or prev_copy.extend_info.get("endScn")
        # 不连续的 scn 轴 仅取最后一段
        scnline = self._saporacle.query_new_log_scnlines(cs=False)[-1]
        if scnline[1] <= prev_scn:
            logger.error(f"Scnline is before previous copy. No need to backup. {prev_scn} {scnline}")
            raise SAPOracleException(SAPOracleErrorCode.NO_NEW_LOG)
        if scnline[0] <= prev_scn:
            logger.info(f"Scnline is continuous without cs. {prev_scn} {scnline}")
            return False
        logger.warn(f"Scnline is not continuous without cs. {prev_scn} {scnline}")

        scnline = self._saporacle.query_new_log_scnlines(cs=True)[-1]
        if scnline[0] <= prev_scn:
            logger.info(f"Scnline is continuous with cs. {prev_scn} {scnline}")
            return True
        logger.error(f"Scnline is not continuous even with cs. {prev_scn} {scnline}")
        raise SAPOracleException(SAPOracleErrorCode.LOG_DISCONTINUOUS)

    @logger_watched(3)
    def _count_restorable_timeline(self, origin_scnline: list[int], origin_timeline: list[int], backup_job: BackupJob) \
            -> list[int]:
        types = [CopyDataTypeEnum.LOG_COPY]
        prev_log = self._query_previous_copy(backup_job.protect_object, types, backup_job.copies[0].id)
        prev_scn = prev_log.extend_info.get("endScn") if prev_log else None
        if prev_log and origin_scnline[0] <= prev_scn:
            timeline = [prev_log.extend_info.get("endTime"), origin_timeline[1]]
            logger.info(f"Restorable with previous log copy. "
                        f"{prev_scn} {origin_scnline} {origin_timeline} --> {timeline}")
            return timeline
        prev_log and logger.info(f"Not restorable with previous log copy. {prev_scn} {origin_scnline}")
        not prev_log and logger.info(f"No previous log copy.")
        types = [CopyDataTypeEnum.FULL_COPY]
        prev_full = self._query_previous_copy(backup_job.protect_object, types, backup_job.copies[0].id)
        prev_scn = prev_full.extend_info.get("backupScn") if prev_full else None
        if prev_full and origin_scnline[0] <= prev_scn:
            timeline = [prev_full.extend_info.get("backupTime"), origin_timeline[1]]
            logger.info(f"Restorable with previous full copy. "
                        f"{prev_scn} {origin_scnline} {origin_timeline} --> {timeline}")
            return timeline
        logger.error(f"Not restorable with previous full copy. {prev_scn} {origin_scnline}")
        raise SAPOracleException(SAPOracleErrorCode.LOG_DISCONTINUOUS)
