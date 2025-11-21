import json
from common.const import ExecuteResultEnum
from hci.services.resource_para import ResourcePara
from hci.logger import log

class ListResRespApi:
    def build_hostpool_resp(az_list:list, scp_info:ResourcePara, type:str, subtype:str, total):
        resource_list = list()
        for az_dict in az_list:
            result_object = {
                "extendInfo":{
                    "details":"{\"remark\":\"\"}",
                    "remark":""
                },
                "inGroup":False,
                "name":az_dict.get("name", ""),
                "parentName":scp_info.get_root_name(),
                "parentId":scp_info.get_root_id(),
                "rootUuid":scp_info.get_root_id(),
                "subType":subtype,
                "type":type,
                "id":az_dict.get("id", "")
            }
            resource_list.append(result_object)
        response_data = {"resourceList": resource_list, "total": total, "errorCode": ExecuteResultEnum.SUCCESS}
        return response_data
    
    def build_host_resp(az_list:list, host_list:list, scp_info:ResourcePara, type:str, subtype:str, total):
        resource_list = list()
        for host_dict in host_list:
            cpu_type = host_dict.get("cpu", {}).get("type", "")
            ip = host_dict.get("ip", "")
            status = 1 if host_dict.get("status", None) == "running" else 2
            details = f'{{"cpuArchitecture": "{cpu_type}", "ip": "{ip}", "isMaintain": "0", "remark": "", "status": "{status}"}}'
            result_object = {
                "extendInfo":{
                    "details":details,
                    "remark":"",
                    "status":status
                },
                "inGroup":False,
                "name":host_dict.get("name", ""),
                "parentName":scp_info.az_id2name(host_dict.get("az_id", ""), az_list),
                "parentId":host_dict.get("az_id", ""),
                "rootUuid":scp_info.get_root_id(),
                "subType":subtype,
                "type":type,
                "id":host_dict.get("id", "")
            }
            resource_list.append(result_object)
        response_data = {"resourceList": resource_list, "total": total, "errorCode": ExecuteResultEnum.SUCCESS}
        return response_data

    def build_vm_resp(vm_list:list, scp_info:ResourcePara, type:str, subtype:str, total):
        resource_list = list()
        for vm_dict in vm_list:
            vm_type = vm_dict.get("vmtype", "None")
            if vm_type != "vm" and vm_type != "derive":
                continue

            cluster_type = vm_dict.get("type", "None")
            if cluster_type != "hci":
                continue

            encrypt_status = vm_dict.get("encrypted", 0)
            networks = vm_dict.get("networks", [])
            ip = "None"
            if len(networks) > 0:
                ip = networks[0].get("ip_address", "None") if networks and isinstance(networks[0], dict) else "None"
            os_type = vm_dict.get("os_type", "None")
            os_name = vm_dict.get("os_name", "None")

            tag_list = vm_dict.get("tags", [])
            description = vm_dict.get("description", "")
            az_id = vm_dict.get("az_id", None)

            status = 1
            if vm_dict.get("status", None) in ("running", "agentless_backup"):
                status = 1
            elif vm_dict.get("status", None) == "stopped":
                status = 2
            elif vm_dict.get("status", None) == "paused_io_error":
                status = 0
            else:
                status = 2

            details_dict = {
                "ip":ip,
                "osType":os_type,
                "osVersion":os_name,
                "remark":"",
                "interfaceList":vm_dict.get("networks", []),
                "diskList":vm_dict.get("disks", []),
                "status":str(status),
                "tags": tag_list,
                "description":description,
                "encrypted": encrypt_status,
                "azId": az_id
            }
            result_object = {
                "extendInfo":{
                    "details":json.dumps(details_dict),
                    "remark":"",
                    "status": str(status)
                },
                "inGroup":False,
                "name":vm_dict.get("name", ""),
                "parentName":vm_dict.get("host_name", ""),
                "parentId":vm_dict.get("host_id", ""),
                "rootUuid":scp_info.get_root_id(),
                "subType":subtype,
                "type":type,
                "id":vm_dict.get("id", "")
            }
            resource_list.append(result_object)
        response_data = {"resourceList": resource_list, "total": total, "errorCode": ExecuteResultEnum.SUCCESS}
        return response_data

    def build_vminfo_resp(vm_info, scp_info:ResourcePara, type:str, subtype:str):
        resource_list = list()
        storage_id = vm_info.get("storage_location", "None")
        disk_list = vm_info.get("disks", [])
        vm_status = 1 if vm_info.get("status", None) == "running" else 2
        boot_disk = vm_info.get("advance_param", {}).get("boot_disk", None)
        for disk_dict in disk_list:
            disk_bus = "virtio" if disk_dict.get("use_virtio", 0) == 1 else "ide"
            dev_id =  disk_dict.get("id", None)
            dev_file = disk_dict.get("storage_file", None)
            size_mb = disk_dict.get("size_mb", 0)
            size_byte = size_mb * 1024 * 1024
            boot_order = 1 if boot_disk == dev_id else 2

            details_dict = {
                "bootOrder": boot_order,
                "bus": disk_bus,
                "dev": dev_id,
                "name": disk_dict.get("id", "None"),
                "preallocation": disk_dict.get("preallocate", "None"),
                "size": size_byte,
                "sourceFile": dev_file,
                "status": str(vm_status),
                "storage": disk_dict.get("storage_name", "None"),
                "storageId": storage_id
            }
            result_object = {
                "extendInfo":{
                    "bus":disk_bus,
                    "details":json.dumps(details_dict),
                    "status":str(vm_status),
                    "storage":disk_dict.get("storage_name", "None"),
                    "storageId":storage_id
                },
                "name":disk_dict.get("id", "None"),
                "parentName":scp_info.get_root_name(),
                "parentId":scp_info.get_root_id(),
                "subType":subtype,
                "type":type,
                "uuid":disk_dict.get("id", "None")
            }
            resource_list.append(result_object)
        response_data = {"resourceList": resource_list, "total": len(disk_list), "errorCode": ExecuteResultEnum.SUCCESS}
        return response_data

    def build_storage_resp(scp_info:ResourcePara, az_list:list, storages_list:list, storages_tag_list:list, type:str, subtype:str):
        resource_list = list()
        for storage_info in storages_list:
            storage_status = 1 if storage_info.get("status", None) == "normal" else 2
            storage_id = storage_info.get("id", None)
            storage_name = storage_info.get("name", None)
            storage_type = storage_info.get("type", None)
            storage_tag_id = storage_info.get("storage_tag_id", "") 

            tag_name = ""
            for tag_info in storages_tag_list:
                if tag_info.get("id", None) == storage_tag_id:
                    tag_name = tag_info.get("name", "")
                    break

            available_mb = storage_info.get("total_mb", 0) - storage_info.get("used_mb", 0)
            details_dict = {
                "capacity": storage_info.get("total_mb", 0),
                "available": available_mb,
                "storageSanId": storage_id,
                "storageSanName": storage_name,
                "storageType": storage_type,
                "storageResourceName": scp_info.az_id2name(storage_info.get("az_id", ""), az_list),
                "type": 0,
                "useType": 0,
                "status": storage_status,
                "storagesTagName": tag_name,
                "storageTagId":storage_tag_id
            }
            result_object = {
                "extendInfo":{
                    "status": storage_status,
                    "details":json.dumps(details_dict)
                },
                "name":storage_name,
                "parentName": scp_info.az_id2name(storage_info.get("az_id", ""), az_list),
                "parentId": storage_info.get("az_id", ""),
                "subType":subtype,
                "type":type,
                "uuid":storage_id
            }
            resource_list.append(result_object)
        response_data = {"resourceList": resource_list, "total": len(resource_list), "errorCode": ExecuteResultEnum.SUCCESS}
        return response_data

    def build_portgrp_resp(scp_info:ResourcePara, az_id:str, az_list:list, bvswitch_list:list, dvswitch_list:list, type:str, subtype:str):
        resource_list = list()
        for bvswitch_info in bvswitch_list:
            if az_id != bvswitch_info.get("az_id", ""):
                continue

            phy_if = bvswitch_info.get("phy_if", [])
            vlan_grp = bvswitch_info.get("vlan_group", [])
            bvswitch_id = bvswitch_info.get("id", "")
            bvswitch_name = bvswitch_info.get("name", "")
            bvswitch_status = 1 if bvswitch_info.get("enable", 1) == 1 else 2
            details_dict = {
                "phyIf": phy_if,
                "vlanGroup": vlan_grp,
                "bvswitchId": bvswitch_id,
                "bvswitchName": bvswitch_name,
                "portNum": len(vlan_grp)
            }

            extend_info = {
                "details":json.dumps(details_dict),
                "status": bvswitch_status
            }

            result_object = {
                "extendInfo": extend_info,
                "name":bvswitch_name,
                "parentName":scp_info.az_id2name(az_id, az_list),
                "parentId":az_id,
                "subType":subtype,
                "type":type,
                "uuid":bvswitch_id
            }
            resource_list.append(result_object)

        for dvswitch_info in dvswitch_list:
            if az_id != dvswitch_info.get("az_id", ""):
                continue
            dvswitch_id = dvswitch_info.get("id", "")
            dvswitch_name = dvswitch_info.get("name", "")
            details_dict = {
                "dvswitchId": dvswitch_id,
                "dvswitchName": dvswitch_name
            }
            extend_info = {
                "details":json.dumps(details_dict),
                "status": 1
            }
            result_object = {
                "extendInfo": extend_info,
                "name":dvswitch_name,
                "parentName":scp_info.az_id2name(az_id, az_list),
                "parentId":az_id,
                "subType":subtype,
                "type":type,
                "uuid":dvswitch_id
            }
            resource_list.append(result_object)
        response_data = {"resourceList": resource_list, "total": len(resource_list), "errorCode": ExecuteResultEnum.SUCCESS}
        return response_data