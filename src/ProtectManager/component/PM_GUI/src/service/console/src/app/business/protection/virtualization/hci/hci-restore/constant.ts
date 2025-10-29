import { DataMap, ResourceType } from 'app/shared';

export const RESOURCE_CONFIG = {
  CNware: {
    // 启用网络适配器的tooltip提示
    tooltip: ResourceType.CNWARE,
    // 网络位置-端口组字段名称
    portName: 'protection_port_group_name_label'
  },
  Nutanix: {
    tooltip: ResourceType.NUTANIX,
    portName: 'protection_nutanix_target name_label'
  },
  HCI: {
    tooltip: ResourceType.HCI,
    portName: 'protection_hci_network_device_label'
  }
};


export const DISK_TYPE_CONFIG = {
  CNware: DataMap.Resource_Type.cNwareDisk.value,
  Nutanix: DataMap.Resource_Type.nutanixDisk.value,
  HCI: DataMap.Resource_Type.HCIDisk.value
};
