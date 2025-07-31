# open-eBackup 1.0.6 Release

## 版本概述

open-eBackup 1.0.6 Release版本，支持open-eBackup一键式界面软件安装与升级功能、支持容器开放开源备份软件部署、支持一键式备份软件与客户端编译构建，提供编译指导文档、完成开源版本源代码进行整改与优化，欢迎大家关注并使用open-eBackup，如有疑问可以通过issues交流，期待您的宝贵建议！

## 关键特性

### 新增特性

* 支持open-eBackup一键式界面软件安装部署与升级功能（备份一体机部署模式）。
* 备份存储容器开放，支持基于open-eBackup开发的软件一键式界面部署（需配套备份存储V200R001C10版本）。
* 新增一键式软件编译构建脚本（支持X86/ARM架构Linux、Windows、AIX操作系统）。

### 开源代码

* 新增开源Oracle、SQL Server、轻量化GaussDB、GaussDB（DWS）、GaussDB T、GBase、DB2、Exchange、AntDB、ClickHouse、Redis等多款数据库应用备份源码。
* 新增开源NAS共享备份源码。
* 对开源版本源代码进行整改与优化，提供稳定的开源软件版本。

### 编译构建指导

* 支持x86/arm架构Linux、Windows、AIX操作系统客户端编译构建。
* 支持x86/arm架构Linux、Windows、AIX操作系统数据库、文件集与虚拟化应用备份插件编译构建。
* 发布x86/arm架构Linux、Windows、AIX操作系统软件编译构建指导文档。
* 发布客户端与备份应用插件编译构建配套二进制包，二进制包下载链接。

### 支持二次开发

* 发布备份一体机部署模式安装部署及升级指导文档。
* 发布备份一体机部署模式安装部署及升级指导文档。
* 发布数据库、虚拟化及文件集应用备份插件二次开发指导文档（8月15日提供）。

## 配套关系

**表1** open-eBackup软件包编译构建与二次开发文档配套关系

| 编译构建配套                 | 获取方式                                                     | 备注                                                         |
| ---------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| open-eBackup软件包           | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-databackup-pid-258115661/software/266003872?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | open-eBackup-1.0.6版本软件包，用于<br/>open-eBackup安装部署与升级，包括<br/>**open-ebackup-1.0.6.zip**及**open-eBackup_1.0.6_DataManager.tgz** |
| open-eBackup源代码           | [下载链接](https://gitcode.com/eBackup/open-eBackup/tree/master/src) | 包含open-eBackup已开源部分源代码，用于软件包编译构建         |
| open-eBackup编译构建二进制包 | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-databackup-pid-258115661/software/266003872?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | 包含open-eBackup二进制包**open-eBackup-bin.tgz**，用于<br/>open-eBackup软件包编译构建 |
| open-eBackup编译构建指导书   | [下载链接](https://gitcode.com/eBackup/open-eBackup/blob/master/doc/build_guide/1.0.6/open-eBackup%E5%BC%80%E6%BA%90%E7%89%88%E6%9C%AC%E7%BC%96%E8%AF%91%E6%9E%84%E5%BB%BA%E6%8C%87%E5%AF%BC%E4%B9%A6.md) | open-eBackup编译构建指导文档                                 |

**表2** 备份一体机部署模式配套关系

| 配套关系             | 版本号                                    | 获取方式                                                     | 备注                                                         |
| -------------------- | ----------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| 专用备份存储软件     | OceanProtect Storage X Series V200R001C10 | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-storage-x-series-pid-262802350/software/263542789) | 备份存储软件配套版本，支持容器开放、支持<br/>备份软件页面安装部署与升级 |
| 专用备份存储软件     | OceanProtect Storage X Series 1.7.0       | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-storage-x-series-pid-262802350/software/262802357?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|262802350) | 备份存储软件配套版本，仅支持备份软件手动安装部署与升级       |
| 专用备份存储软件补丁 | OceanProtect Storage X Series 1.7.0.SPH16 | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-storage-x-series-pid-262802350/software/265216179?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|262802350) | 备份存储软件配套补丁版本，请在安装<br/>OceanProtect Storage X Series 1.7.0版本后升级1.7.0.SPH16 |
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
| Kubernetes CSI备份 | open_eBackup_K8s_BackupImage.tgz | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-databackup-pid-258115661/software/266003872?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | Kubernetes CSI备份时使用，详细使用指导参考用户指南           |
| VMware备份         | VMware_OVF.zip                   | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-databackup-pid-258115661/software/266003872?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | VMware备份副本恢复时使用，详细使用指导参考用户指南           |
| 文件集/卷备份      | open_eBackup_Linux_LiveCD.zip    | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-databackup-pid-258115661/software/266003872?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | Linux操作系统文件集/卷备份副本恢复时使用，详细<br>使用指导参考用户指南 |
| 文件集/卷备份      | open_eBackup_Win10XPE.zip        | [下载链接](https://support.huawei.com/enterprise/zh/flash-storage/oceanprotect-databackup-pid-258115661/software/266003872?idAbsPath=fixnode01\|7919749\|251366268\|250389224\|251366267\|258115661) | Windows操作系统文件集/卷备份副本恢复时使用，详细<br>使用指导参考用户指南 |

## 源代码

open-eBackup代码仓库：https://gitcode.com/eBackup/open-eBackup

本次发布源代码代码分支：master。
