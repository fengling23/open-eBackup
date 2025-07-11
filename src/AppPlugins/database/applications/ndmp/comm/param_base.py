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

import os
import json
import abc

from common.parse_parafile import ParamFileUtil

from ndmp.comm.log import log


class ParamBase(metaclass=abc.ABCMeta):
    def __init__(self, req_id: str):
        self.req_id: str = req_id
        self._param: dict = dict()

    @abc.abstractmethod
    def parse_param(self):
        pass

    @abc.abstractmethod
    def clear(self):
        pass

    @abc.abstractmethod
    def get_src_path(self):
        pass

    @abc.abstractmethod
    def get_dst_path(self):
        pass

    @abc.abstractmethod
    def get_src_ip(self):
        pass

    @abc.abstractmethod
    def get_dst_ip(self):
        pass

    @abc.abstractmethod
    def get_src_auth(self):
        pass

    @abc.abstractmethod
    def get_dst_auth(self):
        pass

    @abc.abstractmethod
    def get_src_pwd(self):
        pass

    @abc.abstractmethod
    def get_dst_pwd(self):
        pass
