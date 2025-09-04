from hci.services.resource import ResourceSCP
from common.const import ExecuteResultEnum

class ListResRespApi:
    def build_hostpool_resp(az_list:list, scp_info:ResourceSCP, type:str, subtype:str, total):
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
    
    def build_host_resp(az_list:list, host_list:list, scp_info:ResourceSCP, type:str, subtype:str, total):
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

    def build_vm_resp(vm_list:list, scp_info:ResourceSCP, type:str, subtype:str, total):
        resource_list = list()
        for vm_dict in vm_list:
            ip = vm_dict.get("networks", [])[0].get("ip_address", "None")
            os_type = vm_dict.get("os_type", "None")
            os_name = vm_dict.get("os_name", "None")
            status = 1 if vm_dict.get("status", None) == "running" else 2
            details = f'{{"ip":"{ip}","osType":"{os_type}","osVersion":"{os_name}","remark":"","status":"{status}"}}'
            result_object = {
                                "extendInfo":{
                                    "details":details,
                                    "remark":"",
                                    "status": status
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