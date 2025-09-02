# open-eBackup 1.0.7 Release

## 版本概述

open-eBackup 1.0.7 Release版本，发布open-eBackup二次开发指导文档，提供数据库、虚拟化及文件集应用备份端到端开发指南与demo开发指导；新增15+款数据库应用插件源码全面开源，包括Oracle、SQL Server、轻量化GaussDB等多款业界主流数据库应用；持续优化软件基础功能。欢迎大家关注并使用open-eBackup，如有疑问可以通过issues交流，期待您的宝贵建议！

## 关键特性

### 应用开源

* **数据库**：15款数据库插件源码全面开源，包括Oracle、SQL Server、轻量化GaussDB、GaussDB（DWS）、GaussDB T、K8S、OceanBase、OpenGauss、GBase、DB2、Exchange、AntDB、ClickHouse、Redis、Exchange等。
* **文件**：新增NAS共享与OBS对象存储备份源码开源。
* **应用**：新增Kubernetes CSI容器备份源码开源。
* 对开源版本源码整改，持续优化软件基础功能。

### 支持二次开发

* 发布open-eBackup二次开发指导文档，提供数据库、虚拟化及文件集等应用备份开发指南，涵盖前端界面、管控面、客户端及生态插件等组件开发。
* 发布open-eBackup二次开发数据库、虚拟化及文件集应用备份demo开发指导与源码。

### 编译构建指导

* 发布open-eBackup软件包jenkins编译构建流水线搭建指导文档。

## 配套文档与软件包

**表1** open-eBackup软件包编译构建与二次开发文档配套关系

| 编译构建配套                 | 获取方式                                                                                                                                                                                                  | 备注                                                         |
| ---------------------------- |-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------| ------------------------------------------------------------ |
| open-eBackup软件包           | [下载链接](https://support.huawei.com/enterprise/zh/data-protection/oceanprotect-databackup-pid-258115661/software/266294166?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661)    | open-eBackup-1.0.7版本软件包，用于<br/>open-eBackup安装部署与升级，包括<br/>**open-ebackup-1.0.7.zip**及**open-eBackup_1.0.7_DataManager.tgz** |
| open-eBackup源代码           | [下载链接](https://gitcode.com/eBackup/open-eBackup/tree/master/src)                                                                                                                                      | 包含open-eBackup已开源部分源代码，用于软件包编译构建         |
| open-eBackup编译构建二进制包 | [下载链接](https://support.huawei.com/enterprise/zh/data-protection/oceanprotect-databackup-pid-258115661/software/266294166?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661)    | 包含open-eBackup二进制包**open-eBackup-bin.tgz**，用于<br/>open-eBackup软件包编译构建 |
| open-eBackup编译构建指导书   | [下载链接](https://gitcode.com/eBackup/open-eBackup/blob/master/doc/build_guide/1.0.6/open-eBackup%E5%BC%80%E6%BA%90%E7%89%88%E6%9C%AC%E7%BC%96%E8%AF%91%E6%9E%84%E5%BB%BA%E6%8C%87%E5%AF%BC%E4%B9%A6.md) | open-eBackup编译构建指导文档                                 |
| open-eBackup二次开发文档     | [下载链接](../development_guide/open-eBackup二次开发指南.md)                                                                                                                                                | open-eBackup二次开发指导文档与demo开发指导                   |

**表2** 备份一体机部署模式配套关系

| 配套关系             | 版本号                                    | 获取方式                                                     | 备注                                                         |
| -------------------- | ----------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| 专用备份存储软件     | OceanProtect Storage X Series V200R001C10 | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-storage-x-series-pid-262802350/software/263542789) | 备份存储软件配套版本，支持容器开放、支持<br/>备份软件页面安装部署与升级 |
| 专用备份存储软件补丁 | OceanProtect X8000 V200R001C10SPC003T     | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-x8000-pid-251807257/software/264763318?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|251807257) | 备份存储软件配套补丁版本，请在安装<br/>OceanProtect Storage X Series V200R001C10版本后升级<br />V200R001C10SPC003T |
| 专用备份存储软件     | OceanProtect Storage X Series 1.7.0       | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-storage-x-series-pid-262802350/software/262802357?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|262802350) | 备份存储软件配套版本，仅支持备份软件手动安装部署与升级       |
| 专用备份存储软件补丁 | OceanProtect Storage X Series 1.7.0.SPH19 | [下载链接](https://support.huawei.com/enterprise/zh/data-protection/oceanprotect-storage-x-series-pid-262802350/software/265665457?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|262802350) | 备份存储软件配套补丁版本，请在安装<br/>OceanProtect Storage X Series 1.7.0版本后升级1.7.0.SPH19 |
| 指导文档             | 安装部署与升级指导文档                    | [下载链接](https://gitcode.com/eBackup/open-eBackup/blob/master/doc/quick_guide/%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8.md) | 备份一体机部署模式安装部署与升级指导文档                     |

**表3** 通用服务器部署模式配套关系

| 配套关系  | 版本号                 | 获取方式                                                     | 备注                                                         |
| --------- | ---------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| openEuler | 22.03 TLS (aarch64)    | [下载链接](https://www.openeuler.openatom.cn/en/download/archive/detail/?version=openEuler%2022.03%20LTS%20SP1) | 通用服务器部署模式宿主机操作系统版本，目前服务端<br/>仅支持arm架构部署 |
| Helm      | 3.13.3及后续版本       | 参考安装指南获取                                             | 用于管理与安装部署open-eBackup镜像文件。                     |
| Docker    | 18.09.0及后续版本      | 参考安装指南获取                                             | 用于管理与运行open-eBackup镜像和容器。                       |
| Kubenetes | 1.23及后续版本         | 参考安装指南获取                                             | 用于管理与运行open-eBackup应用。                             |
| 指导文档  | 安装部署与升级指导文档 | [下载链接](https://gitcode.com/eBackup/open-eBackup/blob/master/doc/quick_guide/%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8.md) | 通用服务器部署模式安装部署与升级指导文档                     |

**表4** 应用配套软件包

| 份应用类型         | 配套软件包                       | 获取方式                                                     | 说明                                                         |
| ------------------ | -------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Kubernetes CSI备份 | open_eBackup_K8s_BackupImage.tgz | [下载链接](https://support.huawei.com/enterprise/zh/data-protection/oceanprotect-databackup-pid-258115661/software/266294166?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | Kubernetes CSI备份时使用，详细使用指导参考用户指南           |
| VMware备份         | VMware_OVF.zip                   | [下载链接](https://support.huawei.com/enterprise/zh/data-protection/oceanprotect-databackup-pid-258115661/software/266294166?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | VMware备份副本恢复时使用，详细使用指导参考用户指南           |
| 文件集/卷备份      | open_eBackup_Linux_LiveCD.zip    | [下载链接](https://support.huawei.com/enterprise/zh/data-protection/oceanprotect-databackup-pid-258115661/software/266294166?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | Linux操作系统文件集/卷备份副本恢复时使用，详细<br>使用指导参考用户指南 |
| 文件集/卷备份      | open_eBackup_Win10XPE.zip        | [下载链接](https://support.huawei.com/enterprise/zh/data-protection/oceanprotect-databackup-pid-258115661/software/266294166?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | Windows操作系统文件集/卷备份副本恢复时使用，详细<br>使用指导参考用户指南 |

## 源代码

open-eBackup代码仓库：https://gitcode.com/eBackup/open-eBackup

本次发布源代码代码分支：master。
