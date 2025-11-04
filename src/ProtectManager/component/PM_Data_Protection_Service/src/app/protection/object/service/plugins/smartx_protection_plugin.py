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
import json
import os
from typing import List
from app.common.logger import get_logger
from app.common.clients.resource_client import ResourceClient
from app.common.enums.resource_enum import ResourceSubTypeEnum
from app.protection.object.common.protection_enums import ResourceFilter
from app.protection.object.schemas.extends.params.cnware_ext_param import CnwareVmExtParam, CnwareHostExtParam
from app.protection.object.service.projected_object_service import build_protection_object_without_task
from app.protection.object.service.protection_plugin import ProtectionPlugin

SERVICES = [
    ResourceSubTypeEnum.SMARTX, ResourceSubTypeEnum.SMARTX_CLUSTER,
    ResourceSubTypeEnum.SMARTX_HOST, ResourceSubTypeEnum.SMARTX_VM
]

log = get_logger(__name__)
class SmartxProtectionPlugin(ProtectionPlugin):

    def do_convert_extend_parameter(self, filter_list: List[ResourceFilter], resource, extend_parameter):
        """
        容器保护的高级参数转化为 CNware 保护的高级参数
            1. 查询当前虚拟机当前的磁盘
            2. 与过滤条件中的磁盘信息进行对比，匹配到符合条件的磁盘信息
            3. 构造 smartx 参数对象
        :param filter_list: 磁盘信息过滤器
        :param resource: CNware 资源
        :param extend_parameter: 容器保护的高级参数
        :return:
        """

        if resource.get("sub_type") in [ResourceSubTypeEnum.SMARTX.value,
                                        ResourceSubTypeEnum.SMARTX_HOST_POOL.value,
                                        ResourceSubTypeEnum.SMARTX_HOST.value]:
            return CnwareHostExtParam(**{
                "agents": extend_parameter.agents,
                "binding_policy": extend_parameter.binding_policy,
                "overwrite": extend_parameter.overwrite,
                "resource_filters": extend_parameter.resource_filters,
                "archive_res_auto_index": extend_parameter.archive_res_auto_index,
                "backup_res_auto_index": extend_parameter.backup_res_auto_index,
                "disk_filters": extend_parameter.disk_filters
            })

        return CnwareVmExtParam(**{
            "agents": extend_parameter.agents,
            "all_disk": "true",
            "archive_res_auto_index": extend_parameter.archive_res_auto_index,
            "backup_res_auto_index": extend_parameter.backup_res_auto_index,
            "disk_info": []
        })

    def build_protection_object(self, resource_info, sla, ext_params):
        log.info(f"from djf_python,smartx build_protection_object,resource_info:{resource_info},sla:{sla},ext_params:{ext_params}")
        return build_protection_object_without_task(resource_info, sla, ext_params)

    def query_sub_resources(self, resource_info):
        log.info(f"from djf_python,query_sub_resources,resource_info:{resource_info}")
        sub_type_list = []
        if resource_info.sub_type == ResourceSubTypeEnum.SMARTX_CLUSTER:
            sub_type_list = [ResourceSubTypeEnum.SMARTX_VM, ResourceSubTypeEnum.SMARTX_HOST]
        if resource_info.sub_type == ResourceSubTypeEnum.SMARTX_HOST:
            sub_type_list = [ResourceSubTypeEnum.SMARTX_VM]
        return ResourceClient.query_resource_list(
            {"path": resource_info.path + os.sep, "sub_type": sub_type_list})

    def query_sub_resources_by_obj(self, obj):
        sub_type_list = []
        if obj.sub_type == ResourceSubTypeEnum.SMARTX_CLUSTER:
            sub_type_list = [ResourceSubTypeEnum.SMARTX_VM, ResourceSubTypeEnum.SMARTX_HOST]
        if obj.sub_type == ResourceSubTypeEnum.SMARTX_HOST:
            sub_type_list = [ResourceSubTypeEnum.SMARTX_VM]
        log.info(f"from djf_python,smartx query_sub_resources_only_vm,obj.path:{obj.path},sub_type:{sub_type_list}")
        return ResourceClient.query_resource_list(
            {"path": obj.path + os.sep, "sub_type": sub_type_list})

    def query_sub_resources_only_vm(self, obj):
        log.info(f"from djf_python,smartx query_sub_resources_only_vm,obj.path:{obj.path},sub_type:{ResourceSubTypeEnum.SMARTX_VM}")
        return ResourceClient.query_resource_list(
            {"path": obj.path + os.sep, "sub_type": ResourceSubTypeEnum.SMARTX_VM})

    def build_task_list(self, sla, resource_id, projected_object, execute_req):
        return []

    def build_ext_parameters(self, ext_parameters):
        return CnwareHostExtParam(**json.loads(ext_parameters))


def create():
    return SmartxProtectionPlugin()
