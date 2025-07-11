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

from dws.commons.common import log
from common.database.db_session import get_db_instance
from dws.database.db_models import BaseModel, DwsIndex, GdsBaseModel, GdsBackupMeta


class DWSIndexFile:
    """
    说明：细粒度索引文件数据库操作接口
        获取会话，进行数据库增、删、改、查操作
    """

    def __init__(self, url):
        log.info(f'DWS index file url: {url}')
        self._database = get_db_instance(url)
        self._database.create_table(BaseModel)

    def insert_record(self, dws_index_data: DwsIndex):
        with self._database.session_scope() as session:
            session.add(dws_index_data)

    def insert_records(self, records):
        """
        功能： 插入多条索引文件记录
        参数：@records 数据列表
        """
        with self._database.session_scope() as session:
            session.add_all(records)

    def query_by_id(self, uid):
        """
        功能： 查询一个type类型多的数据表
        参数：@uid 资源ID
        """
        with self._database.session_scope() as session:
            return session.query(DwsIndex).filter(DwsIndex.UUID == uid).first()

    def query_by_conditions(self, backup_type, name=None):
        """
        功能： 查询一个type类型多的数据表
        参数：@backup_type 参见 dws.common.const.BackupResType
             @name：资源名字
        """
        with self._database.session_scope() as session:
            query = session.query(DwsIndex).filter(DwsIndex.TYPE == backup_type)

            if name:
                query = query.filter(DwsIndex.NAME == name).all()
            return query


class GdsBackupMetaFile:
    """
    说明：GDS备份，表存放位置信息文件数据库操作接口
    包含获取会话，进行数据库增、删、改、查操作
    """

    def __init__(self, url):
        log.info(f'Gds backup meta file url: {url}')
        self._database = get_db_instance(url)

    def create_all_table(self):
        self._database.create_table(GdsBaseModel)

    def insert_record(self, gds_backup_meta: GdsBackupMeta):
        """
        功能： 插入单条表位置信息数据
        参数：@records 数据列表
        """
        with self._database.session_scope() as session:
            session.add(gds_backup_meta)

    def insert_records(self, records):
        """
        功能： 插入多条表位置信息数据
        参数：@records 数据列表
        """
        with self._database.session_scope() as session:
            session.add_all(records)

    def query_all_records(self):
        """
        功能：查询所有GDS备份表数据
        """
        with self._database.session_scope() as session:
            table_list = session.query(GdsBackupMeta).all()
            if not table_list:
                log.error("Get table list failed")
                return []
            return table_list
