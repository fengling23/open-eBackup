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

import logging
import os
import re
import threading

from concurrent_log_handler import ConcurrentRotatingFileHandler

from common.security.anonym_utils.anonymity import Anonymity

LOG_HOME = os.getenv("DATA_BACKUP_AGENT_HOME", "").replace("\\", "/")
PATH = f"{LOG_HOME}/DataBackup/ProtectClient/ProtectClient-E/log/Plugins/GeneralDBPlugin/"
MAX_LOG_FILE_NUM = 30
os.umask(0o027)


class SingletonType(type):
    _instance_lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if not hasattr(cls, "_instance"):
            with SingletonType._instance_lock:
                if not hasattr(cls, "_instance"):
                    cls._instance = super(SingletonType, cls).__call__(*args, **kwargs)
        return cls._instance


class CrlfFormatter(logging.Formatter):
    def formatMessage(self, record):
        message = super(CrlfFormatter, self).formatMessage(record)
        message = re.sub('[\r\n\b]', ' ', message)
        security_message = Anonymity.process(message)
        if security_message != message:
            message = message.replace(record.msg, security_message)
        return message


class Logger(metaclass=SingletonType):

    def __init__(self, application="general_db_wins.log"):
        self.formatter_str = "[%(asctime)s][%(levelname)s][%(message)s][%(funcName)s][%(process)d][%(thread)d]" \
                             "[%(name)s][%(threadName)s][%(filename)s][%(lineno)s]"
        if not os.path.isdir(PATH):
            os.makedirs(PATH)
        filename = os.path.join(PATH, application)
        self.filename = os.path.realpath(filename)
        self.file_handler = ConcurrentRotatingFileHandler(filename=self.filename, maxBytes=50 * 1024 * 1024,
                                                          backupCount=100, use_gzip=True)
        self.stream_handler = logging.StreamHandler()
        _formatter = CrlfFormatter(self.formatter_str)
        self.stream_handler.setFormatter(_formatter)
        self.file_handler.setFormatter(_formatter)

    def get_logger(self):
        logger = logging.getLogger(self.filename)
        logger.setLevel(logging.INFO)
        logger.addHandler(self.stream_handler)
        logger.addHandler(self.file_handler)
        return logger
