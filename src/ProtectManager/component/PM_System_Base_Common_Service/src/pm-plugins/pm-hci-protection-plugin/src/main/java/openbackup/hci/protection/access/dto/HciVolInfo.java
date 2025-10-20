/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
package openbackup.hci.protection.access.dto;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.TypeReference;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;

import lombok.Getter;
import lombok.Setter;
import lombok.extern.slf4j.Slf4j;
import openbackup.data.access.framework.core.common.model.AbstractVmVolInfo;
import openbackup.data.access.framework.core.common.model.CopySnapShotInfo;
import openbackup.data.access.framework.core.common.model.DiskInfo;
import openbackup.data.access.framework.core.common.model.VmSnapMetadata;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.JSONObject;
import org.apache.commons.lang3.StringUtils;

import java.util.List;
import java.util.stream.Collectors;

/**
 * 功能描述
 *
 */
@Setter
@Getter
@Slf4j
@JsonIgnoreProperties(ignoreUnknown = true)
public class HciVolInfo extends AbstractVmVolInfo {

    // 对应 disks 中的字段
    @JsonProperty("adapter_type")
    private String adapterType;

    // 对应 advanced_config 中的 serial_number
    private String serialNumber;

    @JsonProperty("device_id")
    private String deviceId;

    private boolean discard;

    @JsonProperty("disk_type")
    private String diskType;

    @JsonProperty("format_type")
    private String formatType;

    @JsonProperty("size_gb")
    private int sizeGb;

    // 嵌套的 advanced_config 对象
    @JsonProperty("advanced_config")
    private AdvancedConfig advancedConfig;

    @Setter
    @Getter
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class AdvancedConfig {
        @JsonProperty("serial_number")
        private String serialNumber;
    }

    /**
     * 获取UUID（使用序列号作为唯一标识）
     */
    public String getUuid() {
        if (this.advancedConfig != null && StringUtils.isNotBlank(this.advancedConfig.getSerialNumber())) {
            return this.advancedConfig.getSerialNumber();
        }
        // 如果没有序列号，使用设备ID生成UUID
        return this.deviceId;
    }

    /**
     * 获取磁盘名称
     */
    public String getName() {
        return this.deviceId;
    }

    /**
     * 索引磁盘信息转换方法
     *
     * @param properties 配置文件
     * @return 索引磁盘信息
     */
    public static String convert2IndexDiskInfos(JSONObject properties) {
        try {
            List<CopySnapShotInfo> copySnapShotInfos = obtainSnapshotInfos(properties);
            if (copySnapShotInfos.isEmpty()) {
                log.warn("No snapshot info found");
                return "{}";
            }

            log.info("hci copySnapShotInfos:{}", JSON.toJSONString(copySnapShotInfos.get(0)));

            // 逐层解析到disks - 添加空值检查
            JSONObject extendInfo = properties.getJSONObject("extendInfo");
            if (extendInfo == null) {
                log.error("extendInfo not found in properties");
                return "{}";
            }

            JSONObject vmConf = extendInfo.getJSONObject("vm_conf");
            if (vmConf == null) {
                log.error("vm_conf not found in extendInfo");
                return "{}";
            }

            JSONObject hardwareOption = vmConf.getJSONObject("hardware_option");
            if (hardwareOption == null) {
                log.error("hardware_option not found in vm_conf");
                return "{}";
            }

            JSONArray disks = hardwareOption.getJSONArray("disks");
            if (disks == null || disks.isEmpty()) {
                log.warn("No disks found in hardware_option");
                return "{}";
            }

            String diskJson = disks.toString();
            log.info("Extracted disks JSON: {}", diskJson);

            // 解析 disks 数组
            List<HciVolInfo> hciVolInfoList = JSON.parseObject(diskJson, new TypeReference<List<HciVolInfo>>() {});

            if (hciVolInfoList == null || hciVolInfoList.isEmpty()) {
                log.warn("No disk info parsed from disks JSON");
                return "{}";
            }

            // 转换为 DiskInfo 列表
            List<DiskInfo> diskInfos = hciVolInfoList.stream()
                    .map(hciVolInfo -> convertToDiskInfo(hciVolInfo, copySnapShotInfos.get(0)))
                    .collect(Collectors.toList());

            return JSONObject.stringify(new VmSnapMetadata(diskInfos));

        } catch (Exception e) {
            log.error("Error converting to index disk infos", e);
            return "{}";
        }
    }

    /**
     * 将 HciVolInfo 转换为 DiskInfo
     */
    private static DiskInfo convertToDiskInfo(HciVolInfo hciVolInfo, CopySnapShotInfo snapShotInfo) {
        return DiskInfo.builder()
                .guid(hciVolInfo.getUuid())
                .name(hciVolInfo.getName())
                .fileSystemName(snapShotInfo.getParentName())
                .snapshotId(snapShotInfo.getId())
                .snapshotName(snapShotInfo.splitForSnapshotName())
                .build();
    }

    @Override
    public String toString() {
        return "HciVolInfo{" +
                "adapterType='" + adapterType + '\'' +
                ", serialNumber='" + (advancedConfig != null ? advancedConfig.getSerialNumber() : "null") + '\'' +
                ", deviceId='" + deviceId + '\'' +
                ", discard=" + discard +
                ", diskType='" + diskType + '\'' +
                ", formatType='" + formatType + '\'' +
                ", sizeGb=" + sizeGb +
                '}';
    }
}