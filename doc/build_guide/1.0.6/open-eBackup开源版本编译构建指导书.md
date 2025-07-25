# 简介<a name="ZH-CN_TOPIC_0000002349796242"></a>

本文档主要介绍open-eBackup 1.0.6 版本产品大包编译方法，以及编译时所需服务器详细信息，按照该文档要求操作，可以顺利编译出项目所需的产品大包。




## 目的<a name="ZH-CN_TOPIC_0000002349636486"></a>

介绍open-eBackup版本构建，阐述了版本编译环境搭建及编译方式，指导读者完成版本构建。

## 适用范围<a name="ZH-CN_TOPIC_0000002383316925"></a>

本文用于指导open-eBackup版本出包，编译环境搭建和产品软件编译。

## 概述<a name="ZH-CN_TOPIC_0000002383476637"></a>

**图 1**  开源构建<a name="fig136211534111117"></a>  

![](figures/编译.png)

1. 在服务端创建共享目录，为客户端准备空间存放编译后的软件包。

2. 分别在不同的客户端上编译Agent及插件。

3. 在服务端编译环境中打完整客户端大包。

4. 在服务器端编译服务端软件代码，并将客户端与服务端软件包打成完整包。

# 服务端环境准备<a name="ZH-CN_TOPIC_0000002400016949"></a>



## 环境准备<a name="ZH-CN_TOPIC_0000002398335441"></a>




### 硬件要求<a name="ZH-CN_TOPIC_0000002364855496"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a>系统类别</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a>系统资源要求</p>
</td>
</tr>
<tr id="row2359mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2363mcpsimp"><a name="p2363mcpsimp"></a><a name="p2363mcpsimp"></a>ARM服务器或ARM虚拟机</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2365mcpsimp"><a name="p2365mcpsimp"></a><a name="p2365mcpsimp"></a>1.磁盘总容量大于500GB</p>
<p id="p2366mcpsimp"><a name="p2366mcpsimp"></a><a name="p2366mcpsimp"></a>2.交换区内存不能为0</p>
<p id="p10664253144320"><a name="p10664253144320"></a><a name="p10664253144320"></a>3. 内存推荐使用32G以上</p>
<p id="p2367mcpsimp"><a name="p2367mcpsimp"></a><a name="p2367mcpsimp"></a>CPU推荐使用16U以上</p>
</td>
</tr>
</tbody>
</table>

>![](public_sys-resources/icon-caution.gif) **注意：** 
>ARM架构的主机编译后生成open-eBackup引擎ARM类型的软件包。暂不支持X86架构的主机编译。

### 软件要求<a name="ZH-CN_TOPIC_0000002398455325"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="31.920000000000005%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a>软件</p>
</td>
<td class="cellrowborder" valign="top" width="32.480000000000004%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a>用途</p>
</td>
<td class="cellrowborder" valign="top" width="35.6%"><p id="p457173114912"><a name="p457173114912"></a><a name="p457173114912"></a>说明</p>
</td>
</tr>
<tr id="row2288mcpsimp"><td class="cellrowborder" valign="top" width="31.920000000000005%"><p id="p159592288711"><a name="p159592288711"></a><a name="p159592288711"></a>操作系统 openEuler 22.03-tls aarch64</p>
</td>
<td class="cellrowborder" valign="top" width="32.480000000000004%"><p id="p271582710505"><a name="p271582710505"></a><a name="p271582710505"></a>执行编译脚本及镜像</p>
</td>
<td class="cellrowborder" valign="top" width="35.6%"><p id="p4571736491"><a name="p4571736491"></a><a name="p4571736491"></a>用于构建、部署编译镜像容器。</p>
<p id="p1614917352169"><a name="p1614917352169"></a><a name="p1614917352169"></a>下载地址：</p>
<p id="p14530173871611"><a name="p14530173871611"></a><a name="p14530173871611"></a><a href="https://www.openeuler.org/en/download/archive/detail/?version=openEuler 22.03 LTS SP1" target="_blank" rel="noopener noreferrer">https://www.openeuler.org/en/download/archive/detail/?version=openEuler 22.03 LTS SP1</a></p>
</td>
</tr>
<tr id="row344619526915"><td class="cellrowborder" valign="top" width="31.920000000000005%"><p id="p19524184644716"><a name="p19524184644716"></a><a name="p19524184644716"></a>Docker</p>
</td>
<td class="cellrowborder" valign="top" width="32.480000000000004%"><p id="p209871534154717"><a name="p209871534154717"></a><a name="p209871534154717"></a>18.09.0及后续版本</p>
</td>
<td class="cellrowborder" valign="top" width="35.6%"><p id="p1857115314919"><a name="p1857115314919"></a><a name="p1857115314919"></a>编译时通过yum工具下载</p>
</td>
</tr>
<tr id="row10500121724714"><td class="cellrowborder" valign="top" width="31.920000000000005%"><p id="p1398743434714"><a name="p1398743434714"></a><a name="p1398743434714"></a>Helm 18.09.0及后续版本</p>
</td>
<td class="cellrowborder" valign="top" width="32.480000000000004%"><p id="p35011017164711"><a name="p35011017164711"></a><a name="p35011017164711"></a>生成helm部署软件包</p>
</td>
<td class="cellrowborder" valign="top" width="35.6%"><p id="p5987034174713"><a name="p5987034174713"></a><a name="p5987034174713"></a>下载地址：</p>
<p id="p498718342474"><a name="p498718342474"></a><a name="p498718342474"></a><a href="https://github.com/helm/helm/releases/tag/v3.13.3" target="_blank" rel="noopener noreferrer">https://github.com/helm/helm/releases/tag/v3.13.3</a></p>
<p id="p39875347478"><a name="p39875347478"></a><a name="p39875347478"></a><a href="https://get.helm.sh/helm-v3.13.3-linux-arm64.tar.gz" target="_blank" rel="noopener noreferrer">https://get.helm.sh/helm-v3.13.3-linux-arm64.tar.gz</a></p>
</td>
</tr>
<tr id="row25011917184716"><td class="cellrowborder" valign="top" width="31.920000000000005%"><p id="p7501101717470"><a name="p7501101717470"></a><a name="p7501101717470"></a>Git 2.33.0及后续版本</p>
</td>
<td class="cellrowborder" valign="top" width="32.480000000000004%"><p id="p11987183494717"><a name="p11987183494717"></a><a name="p11987183494717"></a>2.33.0及后续版本</p>
</td>
<td class="cellrowborder" valign="top" width="35.6%"><p id="p1757111344914"><a name="p1757111344914"></a><a name="p1757111344914"></a>编译时用于源代码下载</p>
</td>
</tr>
</tbody>
</table>

### 软件安装<a name="ZH-CN_TOPIC_0000002399868593"></a>

1.  使用root用户登录主机。
2.  执行以下命令安装docker

    ```
    yum install -y docker
    ```

3.  执行以下命令安装Helm。

    ```
    tar -zxvf helm-v3.13.3-linux-arm64.tar.gz linux-arm64/helm
    ```

    ```
    cp linux-arm64/helm /usr/local/bin
    ```

4.  执行以下命令安装Git。

    ```
    yum install -y git
    ```

## 共享准备<a name="ZH-CN_TOPIC_0000002399857073"></a>

1.  使用root用户登录主机。
2.  创建并进入源码下载目录。

    此处以将源码下载到目录“/code”为例进行说明，您可根据实际环境进行替换。

    ```
    mkdir -p /code
    ```

    ```
    cd /code
    ```

3.  执行以下命令下载open-eBackup引擎源码。

    ```
    git clone https://gitcode.com/eBackup/open-eBackup.git
    ```

4.  下载[open-eBackup-bin.tgz](https://support.huawei.com/carrier/navi?coltype=software#col=software&detailId=PBI1-263970951&path=PBI1-262732232/PBI1-262732236/PBI1-261607562/PBI1-251366310/PBI1-258115661)到当前目录并解压。 备注：如前期增加过下载白名单，可直接下载；如前期未增加下载白名单，则需向openebackup@163.com发送下载申请，并提供华为support账号。

    ```
    mkdir -p open-eBackup-bin
    tar -zxvf open-eBackup-bin.tgz -C open-eBackup-bin
    ```

5.  创建共享。

    ```
    cd /code/open-eBackup/build
    sh prepare_share_path.sh <binary_path>
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >binary\_path: 二进制包open-eBackup-bin.tgz解压后存放路径。
    >例：sh prepare\_share\_path.sh /code/open-eBackup-bin
    >该步骤会创建对所输入目录会创建两种共享NFS和samba共享，分别在后面的Linux、AIX、windows编译环境中使用到。共享IP即为本机IP地址。

6.  记录主机IP地址，用于编译构建时共享二进制包路径。

# Linux环境编译<a name="ZH-CN_TOPIC_0000002393268581"></a>




## 环境准备<a name="ZH-CN_TOPIC_0000002395265241"></a>





### CentOS 6.10 x86环境编译<a name="ZH-CN_TOPIC_0000002359553782"></a>




#### 硬件要求<a name="ZH-CN_TOPIC_0000002395404693"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a>系统类别</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a>系统资源要求</p>
</td>
</tr>
<tr id="row2359mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2363mcpsimp"><a name="p2363mcpsimp"></a><a name="p2363mcpsimp"></a>ARM服务器或ARM虚拟机</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2365mcpsimp"><a name="p2365mcpsimp"></a><a name="p2365mcpsimp"></a>1.磁盘总容量大于200GB</p>
<p id="p2366mcpsimp"><a name="p2366mcpsimp"></a><a name="p2366mcpsimp"></a>2.交换区内存不能为0</p>
<p id="p2367mcpsimp"><a name="p2367mcpsimp"></a><a name="p2367mcpsimp"></a>3. 内存推荐使用32G以上，CPU推荐使用16U以上</p>
</td>
</tr>
</tbody>
</table>

#### 软件要求<a name="ZH-CN_TOPIC_0000002361884754"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a>软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a>用途</p>
</td>
</tr>
<tr id="row2288mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p159592288711"><a name="p159592288711"></a><a name="p159592288711"></a>操作系统 CentOS 6.10 x86_64</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2295mcpsimp"><a name="p2295mcpsimp"></a><a name="p2295mcpsimp"></a>1.编译公共组件 x86版本</p>
<p id="p5977121184"><a name="p5977121184"></a><a name="p5977121184"></a>2.编译Agent x86版本</p>
<p id="p2296mcpsimp"><a name="p2296mcpsimp"></a><a name="p2296mcpsimp"></a>2.编译插件 x86版本</p>
</td>
</tr>
<tr id="row412915155518"><td class="cellrowborder" valign="top" width="34.52%"><p id="p112941513515"><a name="p112941513515"></a><a name="p112941513515"></a>docker</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p212911518517"><a name="p212911518517"></a><a name="p212911518517"></a>制作docker镜像</p>
</td>
</tr>
<tr id="row344619526915"><td class="cellrowborder" valign="top" width="34.52%"><p id="p04461152599"><a name="p04461152599"></a><a name="p04461152599"></a>git软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p9446852592"><a name="p9446852592"></a><a name="p9446852592"></a>下载代码</p>
</td>
</tr>
</tbody>
</table>

#### 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002361724874"></a>

1.  yum源安装docker

    ```
    yum install -y docker
    ```

2.  配置docker镜像仓库

    vi /etc/docker/daemon.json

    ```
    {
      "registry-mirrors": ["https://hub.docker.com", "https://hub.docker.com", "https://quay.io"],
      "insecure-registries": ["hub.docker.com", "hub.docker.com", "quay.io"],
      "experimental":true
    }
    ```

3.  创建二进制路径

    ```
    mkdir -p /code/open-eBackup-bin
    ```

4.  下载源代码

    ```
    cd /code
    git clone https://gitcode.com/eBackup/open-eBackup.git
    ```

5.  构建编译镜像

    ```
    docker pull centos:6.10
    cd /code/open-eBackup/build
    sh build_agent_container_centos6_x86.sh -p /code/open-eBackup-bin -i xx.xx.xx.xx:/code/open-eBackup-bin
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >1. xx.xx.xx.xx：请参考2.2章节步骤6记录的共享路径IP地址。
    >2. 因为该脚本需要使用yum源安装工具包，如果网络上不能直接链接公网，刚需要设置代理，修改/code/open-eBackup/src/Infrastructure\_OM/ci/build/compile/Dockerfile.centos6-x86，如下图所示：
    >![](figures/zh-cn_image_0000002369239838.png)

6.  启动镜像

    ```
    docker run -it --network host -v /code/open-eBackup:/code/open-eBackup --privileged=true open-ebackup-agent:centos-6-x86
    ```

### CentOS 7.6 x86环境编译<a name="ZH-CN_TOPIC_0000002393228701"></a>




#### 硬件要求<a name="ZH-CN_TOPIC_0000002349636490"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a>系统类别</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a>系统资源要求</p>
</td>
</tr>
<tr id="row2359mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2363mcpsimp"><a name="p2363mcpsimp"></a><a name="p2363mcpsimp"></a>ARM服务器或ARM虚拟机</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2365mcpsimp"><a name="p2365mcpsimp"></a><a name="p2365mcpsimp"></a>1.磁盘总容量大于500GB</p>
<p id="p2366mcpsimp"><a name="p2366mcpsimp"></a><a name="p2366mcpsimp"></a>2.交换区内存不能为0</p>
<p id="p2367mcpsimp"><a name="p2367mcpsimp"></a><a name="p2367mcpsimp"></a>3. 内存推荐使用32G以上，CPU推荐使用16U以上</p>
</td>
</tr>
</tbody>
</table>

#### 软件要求<a name="ZH-CN_TOPIC_0000002383316929"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a>软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a>用途</p>
</td>
</tr>
<tr id="row2288mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p159592288711"><a name="p159592288711"></a><a name="p159592288711"></a>操作系统 CentOS 6.10 x86_64</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2295mcpsimp"><a name="p2295mcpsimp"></a><a name="p2295mcpsimp"></a>1.编译公共组件 x86版本</p>
<p id="p5977121184"><a name="p5977121184"></a><a name="p5977121184"></a>2.编译Agent x86版本</p>
<p id="p2296mcpsimp"><a name="p2296mcpsimp"></a><a name="p2296mcpsimp"></a>2.编译插件 x86版本</p>
</td>
</tr>
<tr id="row344619526915"><td class="cellrowborder" valign="top" width="34.52%"><p id="p04461152599"><a name="p04461152599"></a><a name="p04461152599"></a>git软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p9446852592"><a name="p9446852592"></a><a name="p9446852592"></a>下载代码</p>
</td>
</tr>
</tbody>
</table>

#### 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002395258957"></a>

1.  yum源安装docker

    ```
    yum install -y docker
    ```

2.  配置docker镜像仓库

    vi /etc/docker/daemon.json

    ```
    {
      "registry-mirrors": ["https://hub.docker.com", "https://hub.docker.com", "https://quay.io"],
      "insecure-registries": ["hub.docker.com", "hub.docker.com", "quay.io"],
      "experimental":true
    }
    ```

3.  创建二进制路径

    ```
    mkdir -p /code/open-eBackup-bin
    ```

4.  下载源代码

    ```
    cd /code
    git clone https://gitcode.com/eBackup/open-eBackup.git
    ```

5.  构建编译镜像

    ```
    docker pull centos:7.6.1810
    cd /code/open-eBackup/build
    sh build_agent_container_centos7_x86.sh  -p /code/open-eBackup-bin -i xx.xx.xx.xx:/code/open-eBackup-bin
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >1. xx.xx.xx.xx：请参考2.2章节步骤6记录的共享路径IP地址。
    >2. 因为该脚本需要使用yum源安装工具包，如果网络上不能直接链接公网，刚需要设置代理，修改/code/open-eBackup/src/Infrastructure\_OM/ci/build/compile/Dockerfile.centos7-x86，如下图所示：
    >![](figures/zh-cn_image_0000002402678657.png)

6.  启动容器

    ```
    docker run -it --network host -v /code/open-eBackup:/code/open-eBackup --privileged=true open-ebackup-agent:centos-7-x86
    ```

### CentOS 7.6 arm环境编译<a name="ZH-CN_TOPIC_0000002359713670"></a>




#### 硬件要求<a name="ZH-CN_TOPIC_0000002395404697"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a>系统类别</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a>系统资源要求</p>
</td>
</tr>
<tr id="row2359mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2363mcpsimp"><a name="p2363mcpsimp"></a><a name="p2363mcpsimp"></a>ARM服务器或ARM虚拟机</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2365mcpsimp"><a name="p2365mcpsimp"></a><a name="p2365mcpsimp"></a>1.磁盘总容量大于500GB</p>
<p id="p2366mcpsimp"><a name="p2366mcpsimp"></a><a name="p2366mcpsimp"></a>2.交换区内存不能为0</p>
<p id="p2367mcpsimp"><a name="p2367mcpsimp"></a><a name="p2367mcpsimp"></a>3. 内存推荐使用32G以上，CPU推荐使用16U以上</p>
</td>
</tr>
</tbody>
</table>

#### 软件要求<a name="ZH-CN_TOPIC_0000002361884758"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a>软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a>用途</p>
</td>
</tr>
<tr id="row2288mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p159592288711"><a name="p159592288711"></a><a name="p159592288711"></a>操作系统 CentOS 6.10 ARM</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2295mcpsimp"><a name="p2295mcpsimp"></a><a name="p2295mcpsimp"></a>1.编译公共组件 ARM版本</p>
<p id="p5977121184"><a name="p5977121184"></a><a name="p5977121184"></a>2.编译Agent ARM版本</p>
<p id="p2296mcpsimp"><a name="p2296mcpsimp"></a><a name="p2296mcpsimp"></a>2.编译插件 ARM版本</p>
</td>
</tr>
<tr id="row344619526915"><td class="cellrowborder" valign="top" width="34.52%"><p id="p04461152599"><a name="p04461152599"></a><a name="p04461152599"></a>git软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p9446852592"><a name="p9446852592"></a><a name="p9446852592"></a>下载代码</p>
</td>
</tr>
</tbody>
</table>

#### 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002361724878"></a>

1.  yum源安装docker

    ```
    yum install -y docker
    ```

2.  配置docker镜像仓库

    vi /etc/docker/daemon.json

    ```
    {
      "registry-mirrors": ["https://hub.docker.com", "https://hub.docker.com", "https://quay.io"],
      "insecure-registries": ["hub.docker.com", "hub.docker.com", "quay.io"],
      "experimental":true
    }
    ```

3.  创建二进制路径

    ```
    mkdir -p /code/open-eBackup-bin
    ```

4.  下载源代码

    ```
    cd /code
    git clone https://gitcode.com/eBackup/open-eBackup.git
    ```

5.  构建编译镜像

    ```
    docker pull --platform=arm64 centos:7
    cd /code/open-eBackup/build
    sh build_agent_container_centos7_arm.sh  -p /code/open-eBackup-bin -i xx.xx.xx.xx:/code/open-eBackup-bin
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >1. xx.xx.xx.xx：请参考2.2章节步骤6记录的共享路径IP地址。
    >2. 因为该脚本需要使用yum源安装工具包，如果网络上不能直接链接公网，刚需要设置代理，修改/code/open-eBackup/src/Infrastructure\_OM/ci/build/compile/Dockerfile.centos7-arm，如下图所示：
    >![](figures/zh-cn_image_0000002402839573.png)

6.  启动容器

    ```
    docker run -it --network host -v /code/open-eBackup:/code/open-eBackup --privileged=true open-ebackup-agent:centos-7-arm
    ```

### openEuler 20.03 arm环境编译<a name="ZH-CN_TOPIC_0000002393233785"></a>




#### 硬件要求<a name="ZH-CN_TOPIC_0000002361748784"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a>系统类别</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a>系统资源要求</p>
</td>
</tr>
<tr id="row2359mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2363mcpsimp"><a name="p2363mcpsimp"></a><a name="p2363mcpsimp"></a>ARM服务器或ARM虚拟机</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2365mcpsimp"><a name="p2365mcpsimp"></a><a name="p2365mcpsimp"></a>1.磁盘总容量大于500GB</p>
<p id="p2366mcpsimp"><a name="p2366mcpsimp"></a><a name="p2366mcpsimp"></a>2.交换区内存不能为0</p>
<p id="p2367mcpsimp"><a name="p2367mcpsimp"></a><a name="p2367mcpsimp"></a>3. 内存推荐使用32G以上，CPU推荐使用16U以上</p>
</td>
</tr>
</tbody>
</table>

#### 软件要求<a name="ZH-CN_TOPIC_0000002395428625"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a>软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a>用途</p>
</td>
</tr>
<tr id="row2288mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p159592288711"><a name="p159592288711"></a><a name="p159592288711"></a>操作系统 openEuler 20.03 LTS ARM</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2295mcpsimp"><a name="p2295mcpsimp"></a><a name="p2295mcpsimp"></a>1.编译公共组件 ARM版本</p>
<p id="p5977121184"><a name="p5977121184"></a><a name="p5977121184"></a>2.编译Agent ARM版本</p>
<p id="p2296mcpsimp"><a name="p2296mcpsimp"></a><a name="p2296mcpsimp"></a>2.编译插件 ARM版本</p>
</td>
</tr>
<tr id="row344619526915"><td class="cellrowborder" valign="top" width="34.52%"><p id="p04461152599"><a name="p04461152599"></a><a name="p04461152599"></a>git软件</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p9446852592"><a name="p9446852592"></a><a name="p9446852592"></a>下载代码</p>
</td>
</tr>
</tbody>
</table>

#### 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002395268749"></a>

1.  yum源安装docker

    ```
    yum install -y docker
    ```

2.  下载openEuler-20.03-lts镜像包

    下载地址：https://repo.openeuler.org/openEuler-20.03-LTS/docker\_img/aarch64/openEuler-docker.aarch64.tar.xz

    ```
    docker load openEuler-docker.aarch64.tar.xz
    ```

3.  创建二进制路径

    ```
    mkdir -p /code/open-eBackup-bin
    ```

4.  下载源代码

    ```
    cd /code
    git clone https://gitcode.com/eBackup/open-eBackup.git
    ```

5.  构建编译镜像

    ```
    cd /code/open-eBackup/build
    sh build_agent_container_openeuler20_arm.sh  -p /code/open-eBackup-bin -i xx.xx.xx.xx:/code/open-eBackup-bin
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >1. xx.xx.xx.xx：请参考2.2章节步骤6记录的共享路径IP地址。
    >2. 因为该脚本需要使用yum源安装工具包，如果网络上不能直接链接公网，刚需要设置代理，修改/code/open-eBackup/src/Infrastructure\_OM/ci/build/compile/Dockerfile.openEuler20-arm，如下图所示：
    >![](figures/zh-cn_image_0000002369079990.png)

6.  启动容器

    ```
    docker run -it --network host -v /code/open-eBackup:/code/open-eBackup --privileged=true open-ebackup-agent:openeuler-20-arm
    ```

## 编译流程介绍<a name="ZH-CN_TOPIC_0000002383316941"></a>


### 编译流程介绍<a name="ZH-CN_TOPIC_0000002383476653"></a>

-   总体编译：包括编译和打包两个步骤。适合用在整体出包场景。
-   Agent和插件单独编译：仅包括编译步骤，适合在开发过程中使用，单独编译某个模块。

## 编译构建<a name="ZH-CN_TOPIC_0000002349636506"></a>



### 总体编译<a name="ZH-CN_TOPIC_0000002393378597"></a>

1.  在3.1.1\~3.1.4章节编译容器中分别执行以下编译命令

    ```
    mkdir -p /code/open-eBackup-bin
    sh /code/open-eBackup/build/build_open_source_agent.sh  -p <binary_path> -i <share_path>
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
    >-m 模块名称，默认为“all”，编译所有模块
    >-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径，如果使用本地二进制文件，则不需要设置本参数。
    >例：
    >```
    >sh /code/open-eBackup/build/build_open_source_agent.sh
    >sh /code/open-eBackup/build/build_open_source_agent.sh -i xx.xx.xx.xx:/code/open-eBackup-bin -p /code/open-eBackup-bin
    >```

### 分步编译（分步编译或调测时使用，该步骤可跳过）<a name="ZH-CN_TOPIC_0000002359738504"></a>







#### Agent编译<a name="ZH-CN_TOPIC_0000002359578620"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
sh /code/open-eBackup/build/build_open_source_agent.sh  -p <binary_path> -m agent -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译agent
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>sh /code/open-eBackup/build/build_open_source_agent.sh -m agent
>sh /code/open-eBackup/build/build_open_source_agent.sh  -p /code/open-eBackup-bin -m agent -i xx.xx.xx.xx:/code/open-eBackup-bin
>```

#### 文件集编译<a name="ZH-CN_TOPIC_0000002393298473"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
sh /code/open-eBackup/build/build_open_source_agent.sh  -p <binary_path>  -m file -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译文件集
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>sh /code/open-eBackup/build/build_open_source_agent.sh -m file
>sh /code/open-eBackup/build/build_open_source_agent.sh -p /code/open-eBackup-bin -m file -i xx.xx.xx.xx:/code/open-eBackup-bin
>```

#### NAS共享插件编译<a name="ZH-CN_TOPIC_0000002393378601"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
sh /code/open-eBackup/build/build_open_source_agent.sh  -p <binary_path>  -m nas -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译NAS共享
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>sh /code/open-eBackup/build/build_open_source_agent.sh -m nas
>sh /code/open-eBackup/build/build_open_source_agent.sh -p /code/open-eBackup-bin -m nas -i xx.xx.xx.xx:/code/open-eBackup-bin
>```

#### 对象存储插件编译<a name="ZH-CN_TOPIC_0000002359738508"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
sh /code/open-eBackup/build/build_open_source_agent.sh -p <binary_path> -m object -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译对象存储
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>sh /code/open-eBackup/build/build_open_source_agent.sh -m object
>sh /code/open-eBackup/build/build_open_source_agent.sh -p /code/open-eBackup-bin -m object -i xx.xx.xx.xx:/code/open-eBackup-bin
>```

#### 数据库插件编译<a name="ZH-CN_TOPIC_0000002359578624"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
sh /code/open-eBackup/build/build_open_source_agent.sh -p <binary_path> -m database -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译数据库插件
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>sh /code/open-eBackup/build/build_open_source_agent.sh -m database
>sh /code/open-eBackup/build/build_open_source_agent.sh -p /code/open-eBackup-bin -m database -i xx.xx.xx.xx:/code/open-eBackup-bin
>```

#### 虚拟化插件编译<a name="ZH-CN_TOPIC_0000002393298477"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
sh /code/open-eBackup/build/build_open_source_agent.sh -p <binary_path> -m virtualization -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译虚拟化插件
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>sh /code/open-eBackup/build/build_open_source_agent.sh -m virtualization
>sh /code/open-eBackup/build/build_open_source_agent.sh  -p /code/open-eBackup-bin -m virtualization -i xx.xx.xx.xx:/code/open-eBackup-bin
>```

# Window环境编译（730正式发布时提供）<a name="ZH-CN_TOPIC_0000002393273645"></a>




## 环境准备<a name="ZH-CN_TOPIC_0000002359783690"></a>




### 硬件要求<a name="ZH-CN_TOPIC_0000002361920796"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a>系统类别</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a>系统资源要求</p>
</td>
</tr>
<tr id="row2377mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2381mcpsimp"><a name="p2381mcpsimp"></a><a name="p2381mcpsimp"></a>Windows server2012 x64</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2383mcpsimp"><a name="p2383mcpsimp"></a><a name="p2383mcpsimp"></a>1. 磁盘总容量大于200G</p>
<p id="p2384mcpsimp"><a name="p2384mcpsimp"></a><a name="p2384mcpsimp"></a>2. 内存推荐16G以上，CPU推荐使用8U</p>
</td>
</tr>
</tbody>
</table>

### 软件要求<a name="ZH-CN_TOPIC_0000002395440701"></a>

<a name="table346712372011"></a>
<table><tbody><tr id="row13975124752216"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p19759475227"><a name="p19759475227"></a><a name="p19759475227"></a>软件名称</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%"><p id="p199750474221"><a name="p199750474221"></a><a name="p199750474221"></a>说明</p>
</td>
</tr>
<tr id="row1350083122017"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p7500438206"><a name="p7500438206"></a><a name="p7500438206"></a>visual studio 2017_15.9</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%">&nbsp;&nbsp;</td>
</tr>
<tr id="row45015315206"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p1050111310206"><a name="p1050111310206"></a><a name="p1050111310206"></a>7-Zip</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%">&nbsp;&nbsp;</td>
</tr>
<tr id="row11501103112018"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p1750115318205"><a name="p1750115318205"></a><a name="p1750115318205"></a>CMake 3.24.0</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%"><p id="p20513202552017"><a name="p20513202552017"></a><a name="p20513202552017"></a>版本号是多少？</p>
</td>
</tr>
<tr id="row55011438201"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p195015318207"><a name="p195015318207"></a><a name="p195015318207"></a>gawk</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%"><p id="p195131125192017"><a name="p195131125192017"></a><a name="p195131125192017"></a>版本号是多少？</p>
</td>
</tr>
<tr id="row1501234204"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p1550117319203"><a name="p1550117319203"></a><a name="p1550117319203"></a>Git-2.28.0-64-bit</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%">&nbsp;&nbsp;</td>
</tr>
<tr id="row1150119311201"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p95014382010"><a name="p95014382010"></a><a name="p95014382010"></a>jdk-8u272-windows-x64</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%">&nbsp;&nbsp;</td>
</tr>
<tr id="row125017313202"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p55011342020"><a name="p55011342020"></a><a name="p55011342020"></a>Perl</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%"><p id="p451312511202"><a name="p451312511202"></a><a name="p451312511202"></a>版本号是多少？</p>
</td>
</tr>
<tr id="row14501123162014"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p1450119315208"><a name="p1450119315208"></a><a name="p1450119315208"></a>python-3.9.11-amd64</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%">&nbsp;&nbsp;</td>
</tr>
<tr id="row1450116372019"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p125018318203"><a name="p125018318203"></a><a name="p125018318203"></a>patch</p>
</td>
<td class="cellrowborder" valign="top" width="48.54%"><p id="p7513112513201"><a name="p7513112513201"></a><a name="p7513112513201"></a>版本号？</p>
</td>
</tr>
<tr id="row1450116317200"><td class="cellrowborder" valign="top" width="51.459999999999994%"><p id="p1850117312200"><a name="p1850117312200"></a><a name="p1850117312200"></a>python库和一键安装脚本 <span>requirements.txt   和envset.rar</span></p>
</td>
<td class="cellrowborder" valign="top" width="48.54%">&nbsp;&nbsp;</td>
</tr>
</tbody>
</table>

### 安装编译工具<a name="ZH-CN_TOPIC_0000002395280837"></a>




#### 安装Visual Studio<a name="ZH-CN_TOPIC_0000002395658133"></a>

1.  解压visual studio 2017\_15.9
2.  双击vs\_setup

    ![](figures/zh-cn_image_0000002395659105.png)

3.  配置

解压后双击vs\_setup

选择c++桌面开发 即可，默认安装\(完成后重启，也可全部完成再重启）

#### 安装Python<a name="ZH-CN_TOPIC_0000002361978224"></a>

1.  安装时选择定制化安装

    ![](figures/zh-cn_image_0000002361995904.png)

2.  
3.  选择
4.  

#### 安装其他工具<a name="ZH-CN_TOPIC_0000002395498253"></a>

## 编译流程介绍<a name="ZH-CN_TOPIC_0000002359943594"></a>

## 编译构建<a name="ZH-CN_TOPIC_0000002393423689"></a>

1.  挂载共享

    ```
    sh /code/open-eBackup/build/prepare_share_path.sh <share_ip_address> <target_drive>
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >share\_ip\_address: 共享IP地址，即3.2节点指定的共享IP地址
    >target\_drive: 目标挂载盘符，如：z:

2.  下载代码
3.  



### 总体编译<a name="ZH-CN_TOPIC_0000002368113114"></a>

### Agent和插件单独编译<a name="ZH-CN_TOPIC_0000002368272986"></a>

# AIX环境编译（730正式发布时提供）<a name="ZH-CN_TOPIC_0000002359553786"></a>




## 环境准备<a name="ZH-CN_TOPIC_0000002393343573"></a>

## 下载编译依赖<a name="ZH-CN_TOPIC_0000002359783694"></a>

GCC

CMake 3.14

Python3.9.11

tar

## 编译构建<a name="ZH-CN_TOPIC_0000002359943598"></a>

1.  

# 软件大包构建<a name="ZH-CN_TOPIC_0000002366378540"></a>



## 编译大包<a name="ZH-CN_TOPIC_0000002399858457"></a>

**操作步骤<a name="section123040261592"></a>**

1.  使用root用户登录2.2章节服务器主机。

    ```
    cd /code
    ```

2.  安装Nodejs。

    Nodejs官网（https://nodejs.org/）下载适合您服务器的nodejs包，版本选择18.20.1，解压到open-eBackup-bin目录并重命名为nodejs

    arm64版本下载地址：https://nodejs.org/dist/v18.20.1/node-v18.20.1-linux-arm64.tar.xz

    ```
    tar -xvJf node-v18.20.1-linux-arm64.tar.xz
    mv node-v18.20.1-linux-arm64 open-eBackup-bin/nodejs
    ```

3.  下载openEuler到open-eBackup-bin目录下。

    下载地址为：

    ```
    https://repo.openeuler.org/openEuler-22.03-LTS/docker_img/aarch64/openEuler-docker.aarch64.tar.xz
    ```

4.  下载openGauss到open-eBackup-bin目录

    下载地址为：

    ```
    https://opengauss.obs.cn-south-1.myhuaweicloud.com/5.0.0/arm_2203/openGauss-Lite-5.0.0-openEuler-aarch64.tar.gz
    ```

5.  下载openGauss-Server和openGauss-connector-python-psycopg2到open-eBackup-bin目录下。

    openGuass-Server下载地址为：

    ```
    https://gitee.com/opengauss/openGauss-server/repository/archive/v5.0.0
    ```

    参考如下地址进行编译：

    ```
    https://gitee.com/opengauss/openGauss-server#%E4%BD%BF%E7%94%A8buildsh%E7%BC%96%E8%AF%91%E4%BB%A3%E7%A0%81
    ```

    openGauss-connector-python-psycopg2下载地址为：

    ```
    https://gitee.com/opengauss/openGauss-connector-python-psycopg2/tree/v5.0.0
    ```

    参考如下地址进行编译：

    ```
    https://gitee.com/opengauss/openGauss-connector-python-psycopg2
    ```

    生成openGauss-5.0.0-openEuler-aarch64-Python.tar.gz文件。将该文件拷贝到open-eBackup-bin目录下。

1.  下载openEuler镜像，下载地址为：

    ```
    https://mirrors.aliyun.com/openeuler/openEuler-22.03-LTS/docker_img/aarch64/openEuler-docker.aarch64.tar.xz
    ```

2.  导入基础镜像。

    ```
    docker load -i openEuler-docker.aarch64.tar.xz
    ```

3.  执行以下命令切换目录。

    ```
    cd /open-eBackup/open-eBackup/build
    ```

4.  执行以下命令构建编译镜像。

    ```
    sh build_compile_container.sh
    ```

5.  执行以下命令查询编译镜像。

    ```
    docker image ls
    ```

    输出结果为：

    ```
    REPOSITORY                                        TAG                 IMAGE ID            CREATED             SIZE
    open-ebackup                                     devel               41ce54e25fdc        3 hours ago         1.22GB
    ```

1.  执行以下命令启动编译容器。

    ```
    docker run -it --name open-ebackup -v /code/open-eBackup:/code/open-eBackup -v /var/run/docker.sock:/var/run/docker.sock -v /usr/local/bin/helm:/usr/bin/helm -v /usr/bin/docker:/usr/bin/docker open-ebackup:devel /bin/bash
    ```

2.  在容器中执行以下命令切换路径。

    ```
    cd /code/open-eBackup/build
    ```

3.  执行以下命令进行客户端打包。

    ```
    export Version=<version>
    export MS_IMAGE_TAG=<image_tag>
    sh /code/open-eBackup/build/package_open_source_agent.sh -p <binary_path>
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    ><version\>：软件包版本号，例如1.0.6，可自行定义。
    ><image\_tag\>：镜像包版本号，例如1.0.6.019，可自行定义，向后升级软件时需要递增版本号，如1.0.6.020。
    >-p 二进制所放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
    >例：
    >```
    >export Version=1.0.6
    >export MS_IMAGE_TAG=1.0.6.019
    >sh /code/open-eBackup/build/package_open_source_agent.sh
    >sh /code/open-eBackup/build/package_open_source_agent.sh -p /code/open-eBackup-bin
    >```

4.  执行以下命令进行服务端打包。

    ```
    sh package_open_source_final.sh <workspace_dir> <code_path> <binary_path>
    如：sh package_open_source_final.sh /code /code/open-eBackup /code/open-eBackup-bin /code/gui
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >workspace\_dir: 编译的工作路径，是代码路径和二进制目录的根目录, 默认：/code
    >code\_path: 代码存放路径, 默认：/code/open-eBackup
    >binary\_path: 二进制存放路径，默认：/code/open-eBackup-bin
    >```
    >如：sh package_open_source_final.sh
    >    sh package_open_source_final.sh /code /code/open-eBackup /code/open-eBackup-bin
    >```

    编译完成后会在/code/open-eBackup/src/DPAProduct/package目录下生成open-ebackup-<version\>.zip文件。

## 软件签名（一体机部署模式必选，通用服务器部署模式跳过）<a name="ZH-CN_TOPIC_0000002366218668"></a>

执行如下命令签名软件包：

```
cd /code/open-eBackup/build
sh sign_open_source_package.sh <open-eBackup-package> <ROOT_KEY> <ROOT_CRT>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>open-eBackup-package：open-eBackup的软件包名称
>ROOT\_KEY：证书秘钥
>ROOT\_CET：证书文件

# FAQ<a name="ZH-CN_TOPIC_0000002383476677"></a>

