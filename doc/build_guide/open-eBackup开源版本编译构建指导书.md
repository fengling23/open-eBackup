# 1. 简介<a name="ZH-CN_TOPIC_0000002349796242"></a>

本文档主要介绍open-eBackup 1.0.6 版本产品大包编译方法，以及编译时所需服务器详细信息，按照该文档要求操作，可以顺利编译出项目所需的产品大包。




## 1.1. 目的<a name="ZH-CN_TOPIC_0000002349636486"></a>

介绍open-eBackup版本构建，阐述了版本编译环境搭建及编译方式，指导读者完成版本构建。

## 1.2. 适用范围<a name="ZH-CN_TOPIC_0000002383316925"></a>

本文用于指导open-eBackup版本出包，编译环境搭建和产品软件编译。

## 1.3. 概述<a name="ZH-CN_TOPIC_0000002383476637"></a>

**图 1**  开源构建<a name="fig136211534111117"></a>  

![](figures/编译.png)

1. 在服务端创建共享目录，为客户端准备空间存放编译后的软件包。

2. 分别在不同的客户端上编译Agent及插件。

3. 在服务端编译环境中打完整客户端大包。

4. 在服务器端编译服务端软件代码，并将客户端与服务端软件包打成完整包。

# 2. 服务端环境准备<a name="ZH-CN_TOPIC_0000002400016949"></a>



## 2.1. 环境准备<a name="ZH-CN_TOPIC_0000002398335441"></a>




### 2.1.1. 硬件要求<a name="ZH-CN_TOPIC_0000002364855496"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a><strong id="b17346192471218"><a name="b17346192471218"></a><a name="b17346192471218"></a>系统类别</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a><strong id="b518783016127"><a name="b518783016127"></a><a name="b518783016127"></a>系统资源要求</strong></p>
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

### 2.1.2. 软件要求<a name="ZH-CN_TOPIC_0000002398455325"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="31.920000000000005%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a><strong id="b1388183917125"><a name="b1388183917125"></a><a name="b1388183917125"></a>软件</strong></p>
</td>
<td class="cellrowborder" valign="top" width="32.480000000000004%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a><strong id="b589113914127"><a name="b589113914127"></a><a name="b589113914127"></a>用途</strong></p>
</td>
<td class="cellrowborder" valign="top" width="35.6%"><p id="p457173114912"><a name="p457173114912"></a><a name="p457173114912"></a><strong id="b14901539111212"><a name="b14901539111212"></a><a name="b14901539111212"></a>说明</strong></p>
</td>
</tr>
<tr id="row2288mcpsimp"><td class="cellrowborder" valign="top" width="31.920000000000005%"><p id="p159592288711"><a name="p159592288711"></a><a name="p159592288711"></a>操作系统 openEuler 22.03-lts aarch64</p>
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

### 2.1.3. 软件安装<a name="ZH-CN_TOPIC_0000002399868593"></a>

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

## 2.2. 共享准备<a name="ZH-CN_TOPIC_0000002399857073"></a>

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
    tar -zxvf open-eBackup-bin.tgz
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

# 3. Linux环境编译<a name="ZH-CN_TOPIC_0000002393268581"></a>




## 3.1. 环境准备<a name="ZH-CN_TOPIC_0000002395265241"></a>





### 3.1.1. CentOS 6.10 x86环境编译<a name="ZH-CN_TOPIC_0000002359553782"></a>




#### 3.1.1.1. 硬件要求<a name="ZH-CN_TOPIC_0000002395404693"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a><strong id="b711874561211"><a name="b711874561211"></a><a name="b711874561211"></a>系统类别</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a><strong id="b1611974510121"><a name="b1611974510121"></a><a name="b1611974510121"></a>系统资源要求</strong></p>
</td>
</tr>
<tr id="row2359mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2363mcpsimp"><a name="p2363mcpsimp"></a><a name="p2363mcpsimp"></a>x86服务器或x86虚拟机</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2365mcpsimp"><a name="p2365mcpsimp"></a><a name="p2365mcpsimp"></a>1.磁盘总容量大于200GB</p>
<p id="p2366mcpsimp"><a name="p2366mcpsimp"></a><a name="p2366mcpsimp"></a>2.交换区内存不能为0</p>
<p id="p2367mcpsimp"><a name="p2367mcpsimp"></a><a name="p2367mcpsimp"></a>3. 内存推荐使用32G以上，CPU推荐使用16U以上</p>
</td>
</tr>
</tbody>
</table>

#### 3.1.1.2. 软件要求<a name="ZH-CN_TOPIC_0000002361884754"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a><strong id="b1482574781211"><a name="b1482574781211"></a><a name="b1482574781211"></a>软件</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a><strong id="b1182624791216"><a name="b1182624791216"></a><a name="b1182624791216"></a>用途</strong></p>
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

#### 3.1.1.3. 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002361724874"></a>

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

### 3.1.2. CentOS 7.6 x86环境编译<a name="ZH-CN_TOPIC_0000002393228701"></a>




#### 3.1.2.1. 硬件要求<a name="ZH-CN_TOPIC_0000002349636490"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a><strong id="b14822155516122"><a name="b14822155516122"></a><a name="b14822155516122"></a>系统类别</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a><strong id="b19822125519124"><a name="b19822125519124"></a><a name="b19822125519124"></a>系统资源要求</strong></p>
</td>
</tr>
<tr id="row2359mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2363mcpsimp"><a name="p2363mcpsimp"></a><a name="p2363mcpsimp"></a>x86服务器或x86虚拟机</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2365mcpsimp"><a name="p2365mcpsimp"></a><a name="p2365mcpsimp"></a>1.磁盘总容量大于500GB</p>
<p id="p2366mcpsimp"><a name="p2366mcpsimp"></a><a name="p2366mcpsimp"></a>2.交换区内存不能为0</p>
<p id="p2367mcpsimp"><a name="p2367mcpsimp"></a><a name="p2367mcpsimp"></a>3. 内存推荐使用32G以上，CPU推荐使用16U以上</p>
</td>
</tr>
</tbody>
</table>

#### 3.1.2.2. 软件要求<a name="ZH-CN_TOPIC_0000002383316929"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a><strong id="b182421459101217"><a name="b182421459101217"></a><a name="b182421459101217"></a>软件</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a><strong id="b122431959131211"><a name="b122431959131211"></a><a name="b122431959131211"></a>用途</strong></p>
</td>
</tr>
<tr id="row2288mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p159592288711"><a name="p159592288711"></a><a name="p159592288711"></a>操作系统 CentOS 7.6 x86_64</p>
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

#### 3.1.2.3. 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002395258957"></a>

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

### 3.1.3. CentOS 7.6 arm环境编译<a name="ZH-CN_TOPIC_0000002359713670"></a>




#### 3.1.3.1. 硬件要求<a name="ZH-CN_TOPIC_0000002395404697"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a><strong id="b139451945134"><a name="b139451945134"></a><a name="b139451945134"></a>系统类别</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a><strong id="b1395511471319"><a name="b1395511471319"></a><a name="b1395511471319"></a>系统资源要求</strong></p>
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

#### 3.1.3.2. 软件要求<a name="ZH-CN_TOPIC_0000002361884758"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a><strong id="b91299815135"><a name="b91299815135"></a><a name="b91299815135"></a>软件</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a><strong id="b1013012816134"><a name="b1013012816134"></a><a name="b1013012816134"></a>用途</strong></p>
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

#### 3.1.3.3. 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002361724878"></a>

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

### 3.1.4. openEuler 20.03 arm环境编译<a name="ZH-CN_TOPIC_0000002393233785"></a>




#### 3.1.4.1. 硬件要求<a name="ZH-CN_TOPIC_0000002361748784"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a><strong id="b15991101215133"><a name="b15991101215133"></a><a name="b15991101215133"></a>系统类别</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a><strong id="b80151351318"><a name="b80151351318"></a><a name="b80151351318"></a>系统资源要求</strong></p>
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

#### 3.1.4.2. 软件要求<a name="ZH-CN_TOPIC_0000002395428625"></a>

<a name="table2264mcpsimp"></a>
<table><tbody><tr id="row2270mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2274mcpsimp"><a name="p2274mcpsimp"></a><a name="p2274mcpsimp"></a><strong id="b1547021611134"><a name="b1547021611134"></a><a name="b1547021611134"></a>软件</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2276mcpsimp"><a name="p2276mcpsimp"></a><a name="p2276mcpsimp"></a><strong id="b9471916181313"><a name="b9471916181313"></a><a name="b9471916181313"></a>用途</strong></p>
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

#### 3.1.4.3. 构建编译容器镜像<a name="ZH-CN_TOPIC_0000002395268749"></a>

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

## 3.2. 编译流程介绍<a name="ZH-CN_TOPIC_0000002383316941"></a>


### 3.2.1. 编译流程介绍<a name="ZH-CN_TOPIC_0000002383476653"></a>

-   总体编译：包括编译和打包两个步骤。适合用在整体出包场景。
-   Agent和插件单独编译：仅包括编译步骤，适合在开发过程中使用，单独编译某个模块。

## 3.3. 编译构建<a name="ZH-CN_TOPIC_0000002349636506"></a>



### 3.3.1. 总体编译<a name="ZH-CN_TOPIC_0000002393378597"></a>

1.  在3.1.1\~3.1.4章节编译容器中分别执行以下编译命令

    ```
    mkdir -p /code/open-eBackup-bin
    sh /code/open-eBackup/build/build_open_source_agent.sh -p <binary_path> -i <share_path>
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

### 3.3.2. 分步编译（分步编译或调测时使用，该步骤可跳过）<a name="ZH-CN_TOPIC_0000002359738504"></a>







#### 3.3.2.1. Agent编译<a name="ZH-CN_TOPIC_0000002359578620"></a>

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

#### 3.3.2.2. 文件集编译<a name="ZH-CN_TOPIC_0000002393298473"></a>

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

#### 3.3.2.3. NAS共享插件编译<a name="ZH-CN_TOPIC_0000002393378601"></a>

>![](public_sys-resources/icon-caution.gif) **注意：** 
>由于NAS模块与其它模块在编译公共模块时的编译选项配置不同，公共模块的编译缓存可能会造成编译出的动态库在使用时存在链接错误的动态库等问题，在这种情况下需要清理公共模块的编译缓存后再进行编译。
>删除编译缓存可以使用
>```
>sh /code/open-eBackup/build/build_open_source_agent.sh  -m remove
>```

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

#### 3.3.2.4. 对象存储插件编译<a name="ZH-CN_TOPIC_0000002359738508"></a>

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

#### 3.3.2.5. 数据库插件编译<a name="ZH-CN_TOPIC_0000002359578624"></a>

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

#### 3.3.2.6. 虚拟化插件编译<a name="ZH-CN_TOPIC_0000002393298477"></a>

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

# 4. Window环境编译<a name="ZH-CN_TOPIC_0000002393273645"></a>




## 4.1. 环境准备<a name="ZH-CN_TOPIC_0000002359783690"></a>




### 4.1.1. 硬件要求<a name="ZH-CN_TOPIC_0000002361920796"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a><strong id="b18693629141312"><a name="b18693629141312"></a><a name="b18693629141312"></a>系统类别</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a><strong id="b1569332914135"><a name="b1569332914135"></a><a name="b1569332914135"></a>系统资源要求</strong></p>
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

### 4.1.2. 软件要求<a name="ZH-CN_TOPIC_0000002395440701"></a>

<a name="table346712372011"></a>
<table><tbody><tr id="row13975124752216"><td class="cellrowborder" valign="top" width="44.74%"><p id="p19759475227"><a name="p19759475227"></a><a name="p19759475227"></a><strong id="b1490184915363"><a name="b1490184915363"></a><a name="b1490184915363"></a>软件名称</strong></p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p154811930193616"><a name="p154811930193616"></a><a name="p154811930193616"></a><strong id="b1250264943611"><a name="b1250264943611"></a><a name="b1250264943611"></a>版本号</strong></p>
</td>
</tr>
<tr id="row1350083122017"><td class="cellrowborder" valign="top" width="44.74%"><p id="p7500438206"><a name="p7500438206"></a><a name="p7500438206"></a>Visual Studio 2017 professional</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p248123053615"><a name="p248123053615"></a><a name="p248123053615"></a>15.9.24</p>
</td>
</tr>
<tr id="row45015315206"><td class="cellrowborder" valign="top" width="44.74%"><p id="p1050111310206"><a name="p1050111310206"></a><a name="p1050111310206"></a>7-Zip</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p1048120302369"><a name="p1048120302369"></a><a name="p1048120302369"></a>19.00</p>
</td>
</tr>
<tr id="row11501103112018"><td class="cellrowborder" valign="top" width="44.74%"><p id="p1750115318205"><a name="p1750115318205"></a><a name="p1750115318205"></a>CMake</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p124811530173611"><a name="p124811530173611"></a><a name="p124811530173611"></a>3.24.0-rcl</p>
</td>
</tr>
<tr id="row55011438201"><td class="cellrowborder" valign="top" width="44.74%"><p id="p195015318207"><a name="p195015318207"></a><a name="p195015318207"></a>gawk</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p34811830153619"><a name="p34811830153619"></a><a name="p34811830153619"></a>3.1.0</p>
</td>
</tr>
<tr id="row1150119311201"><td class="cellrowborder" valign="top" width="44.74%"><p id="p95014382010"><a name="p95014382010"></a><a name="p95014382010"></a>JDK</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p8482330103617"><a name="p8482330103617"></a><a name="p8482330103617"></a>1.8（windows 64bit）</p>
</td>
</tr>
<tr id="row125017313202"><td class="cellrowborder" valign="top" width="44.74%"><p id="p55011342020"><a name="p55011342020"></a><a name="p55011342020"></a>Perl</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p9482103013361"><a name="p9482103013361"></a><a name="p9482103013361"></a>5.16.3</p>
</td>
</tr>
<tr id="row14501123162014"><td class="cellrowborder" valign="top" width="44.74%"><p id="p1450119315208"><a name="p1450119315208"></a><a name="p1450119315208"></a>python-3.9.11-amd64</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p184821630153617"><a name="p184821630153617"></a><a name="p184821630153617"></a>3.9.11</p>
</td>
</tr>
<tr id="row1450116372019"><td class="cellrowborder" valign="top" width="44.74%"><p id="p125018318203"><a name="p125018318203"></a><a name="p125018318203"></a>patch</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p154821730123615"><a name="p154821730123615"></a><a name="p154821730123615"></a>2.5.9</p>
</td>
</tr>
<tr id="row151511547404"><td class="cellrowborder" valign="top" width="44.74%"><p id="p3515115417405"><a name="p3515115417405"></a><a name="p3515115417405"></a>git</p>
</td>
<td class="cellrowborder" valign="top" width="55.26%"><p id="p859283019415"><a name="p859283019415"></a><a name="p859283019415"></a>2.28.0.windows.1</p>
</td>
</tr>
</tbody>
</table>

### 4.1.3. 安装编译工具<a name="ZH-CN_TOPIC_0000002395280837"></a>





#### 4.1.3.1. 安装Visual Studio<a name="ZH-CN_TOPIC_0000002395658133"></a>

1.  下载Visual Studio 2017 professional后解压，点击vs\_setup开始安装
2.  选择“使用C++的桌面开发”，默认安装。![](figures/zh-cn_image_0000002372658790.png)
3.  安装完成后重启主机。

#### 4.1.3.2. 下载依赖的编译工具<a name="ZH-CN_TOPIC_0000002361978224"></a>

1.  参考4.1.2 软件要求章节，下载7-Zip、CMake、gawk、Perl及patch依赖编译工具后，解压至C:\\buildtools（或其他指定目录）路径。
2.  设置Path系统环境变量，设置的路径对应编译工具路径。

    ![](figures/zh-cn_image_0000002406926169.png)

3.  安装OpenJDK，请从官网下载 jdk-8-windows-x64安装包，解压后默认安装。

    ![](figures/zh-cn_image_0000002376263694.png)

#### 4.1.3.3. 安装Python<a name="ZH-CN_TOPIC_0000002395498253"></a>

1.  请从官网下载python-3.9.11-amd64.exe后按步骤安装。
2.  安装时选择定制化安装。

    ![](figures/zh-cn_image_0000002370552620.png)

3.  ![](figures/zh-cn_image_0000002406491689.png)
4.  选择添加环境变量

    ![](figures/zh-cn_image_0000002406492025.png)

5.  点Install后出现successful

    ![](figures/zh-cn_image_0000002370392736.png)

6.  安装Python依赖。在Python安装完成后，请下载requirements.txt，在requirements.txt路径下执行以下命令下载依赖。

    ```
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/
    ```

    注：如果有安装失败的包，请访问https://pypi.org搜索对应的名称和版本，下载后完成安装。

#### 4.1.3.4. windows系统编码格式设置与日期格式设置<a name="ZH-CN_TOPIC_0000002404037837"></a>

1.  编码格式：控制面板---更改日期时间或数字格式---管理---更改系统区域设置---使用Unicode UTF —8提供全球语言支持![](figures/zh-cn_image_0000002404038313.png)
2.  时间格式：控制面板---更改日期时间或数字格式--短日期---yyyy/MM/dd![](figures/zh-cn_image_0000002404118521.png)
3.  用cmd测试，命令：date /t 确保输出格式为 yyyy/mm/dd   否则时间戳获取有问题。

    ![](figures/zh-cn_image_0000002406492885.png)

## 4.2. 编译流程介绍<a name="ZH-CN_TOPIC_0000002359943594"></a>

-   总体编译：包括编译和打包两个步骤，适合用在整体出包场景。
-   Agent和插件单独编译：仅包括编译步骤，适合在开发过程中使用，单独编译某个模块。

## 4.3. 编译构建<a name="ZH-CN_TOPIC_0000002393423689"></a>

1.  下载代码

    在代码目录下，打开git-bash，执行

    ```
    git clone https://gitcode.com/eBackup/open-eBackup.git
    ```

2.  进入cmd或powershell
3.  挂载共享

    ```
    .\open-eBackup\build\prepare_share_path.bat <share_path>
    ```

    ![](figures/zh-cn_image_0000002408812325.png)

    >![](public_sys-resources/icon-note.gif) **说明：** 
    ><share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径，如果使用本地二进制文件，则不需要设置本参数。
    >执行脚本会将共享挂载到windows环境的Z卷（可以通过修改脚本中的"set drive=z:" 来更改挂载位置）
    >例：
    >```
    >.\open-eBackup\build\prepare_share_path.bat \\xx.xx.xx.xx\open-eBackup
    >```



### 4.3.1. 总体编译<a name="ZH-CN_TOPIC_0000002368113114"></a>

在windows编译环境中执行以下编译命令

```
.\open-eBackup\build\package_open_source_agent.bat <binary_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
><binary\_path\>：<binary\_path\>二进制所存放路径
>package\_open\_source\_agent.bat 脚本会执行编译和打包的过程，如只需编译调试不需要打包可以执行build\_open\_source\_agent.bat脚本

### 4.3.2. 分步编译<a name="ZH-CN_TOPIC_0000002368272986"></a>





#### 4.3.2.1. Agent编译<a name="ZH-CN_TOPIC_0000002371910108"></a>

执行如下命令编译

```
.\open-eBackup\build\build_open_source_agent.bat <binary_path> agent
```

>![](public_sys-resources/icon-note.gif) **说明：** 
><binary\_path\>：二进制仓共享路径

#### 4.3.2.2. 文件集编译<a name="ZH-CN_TOPIC_0000002405469857"></a>

执行如下命令编译

```
.\open-eBackup\build\build_open_source_agent.bat <binary_path> file
```

>![](public_sys-resources/icon-note.gif) **说明：** 
><binary\_path\>：二进制仓共享路径

#### 4.3.2.3. 数据库插件编译<a name="ZH-CN_TOPIC_0000002405589737"></a>

执行如下命令编译

```
.\open-eBackup\build\build_open_source_agent.bat <binary_path> database
```

>![](public_sys-resources/icon-note.gif) **说明：** 
><binary\_path\>：二进制仓共享路径

#### 4.3.2.4. 虚拟化插件编译<a name="ZH-CN_TOPIC_0000002371750212"></a>

执行如下命令编译

```
.\open-eBackup\build\build_open_source_agent.bat <binary_path> virtualization
```

>![](public_sys-resources/icon-note.gif) **说明：** 
><binary\_path\>：二进制仓共享路径

# 5. AIX环境编译<a name="ZH-CN_TOPIC_0000002359553786"></a>




## 5.1. 环境准备<a name="ZH-CN_TOPIC_0000002393343573"></a>



### 5.1.1. 硬件要求<a name="ZH-CN_TOPIC_0000002405224549"></a>

<a name="table2346mcpsimp"></a>
<table><tbody><tr id="row2352mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2356mcpsimp"><a name="p2356mcpsimp"></a><a name="p2356mcpsimp"></a><strong id="b62892448135"><a name="b62892448135"></a><a name="b62892448135"></a>系统类别</strong></p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2358mcpsimp"><a name="p2358mcpsimp"></a><a name="p2358mcpsimp"></a><strong id="b2298124431314"><a name="b2298124431314"></a><a name="b2298124431314"></a>系统资源要求</strong></p>
</td>
</tr>
<tr id="row2377mcpsimp"><td class="cellrowborder" valign="top" width="34.52%"><p id="p2381mcpsimp"><a name="p2381mcpsimp"></a><a name="p2381mcpsimp"></a>AIX 6.1或以上</p>
</td>
<td class="cellrowborder" valign="top" width="65.48%"><p id="p2383mcpsimp"><a name="p2383mcpsimp"></a><a name="p2383mcpsimp"></a>1. 磁盘总容量大于200G</p>
<p id="p2384mcpsimp"><a name="p2384mcpsimp"></a><a name="p2384mcpsimp"></a>2. 内存推荐16G以上，CPU推荐使用8U</p>
</td>
</tr>
</tbody>
</table>

### 5.1.2. 软件要求<a name="ZH-CN_TOPIC_0000002371824788"></a>

<a name="table346712372011"></a>
<table><tbody><tr id="row13975124752216"><td class="cellrowborder" valign="top" width="51.42%"><p id="p19759475227"><a name="p19759475227"></a><a name="p19759475227"></a><strong id="b197820486136"><a name="b197820486136"></a><a name="b197820486136"></a>软件名称</strong></p>
</td>
<td class="cellrowborder" valign="top" width="48.58%"><p id="p199750474221"><a name="p199750474221"></a><a name="p199750474221"></a><strong id="b12783124881314"><a name="b12783124881314"></a><a name="b12783124881314"></a>说明</strong></p>
</td>
</tr>
<tr id="row1350083122017"><td class="cellrowborder" valign="top" width="51.42%"><p id="p7500438206"><a name="p7500438206"></a><a name="p7500438206"></a>GCC</p>
</td>
<td class="cellrowborder" valign="top" width="48.58%"><p id="p1151312518209"><a name="p1151312518209"></a><a name="p1151312518209"></a>gcc 8.3.0</p>
</td>
</tr>
<tr id="row45015315206"><td class="cellrowborder" valign="top" width="51.42%"><p id="p1050111310206"><a name="p1050111310206"></a><a name="p1050111310206"></a>CMake</p>
</td>
<td class="cellrowborder" valign="top" width="48.58%"><p id="p251352592019"><a name="p251352592019"></a><a name="p251352592019"></a>3.14</p>
</td>
</tr>
<tr id="row11501103112018"><td class="cellrowborder" valign="top" width="51.42%"><p id="p1750115318205"><a name="p1750115318205"></a><a name="p1750115318205"></a>bash</p>
</td>
<td class="cellrowborder" valign="top" width="48.58%"><p id="p20513202552017"><a name="p20513202552017"></a><a name="p20513202552017"></a>3.2</p>
</td>
</tr>
</tbody>
</table>

## 5.2. 安装编译工具<a name="ZH-CN_TOPIC_0000002374482048"></a>

**GCC安装：<a name="section913022812221"></a>**

1.  下载gcc-8.3.0 rpm包
2.  安装gcc8-8.3.0-4.aix6.1.ppc.rpm

    ```
    rpm -ivh gcc8-8.3.0-4.aix6.1.ppc.rpm
    ```

**CMake安装：<a name="section94843578224"></a>**

1.  下载CMake 3.14 rpm包
2.  安装cmake-3.14.3-1.aix6.1.ppc.rpm

    ```
    rpm -ivh cmake-3.14.3-1.aix6.1.ppc.rpm 
    ```

**Bash安装：<a name="section1458310115234"></a>**

1.  下载bash-3.2 rpm包
2.  安装bash-3.2.aix6.1.ppc.rpm

    ```
    rpm -ivh bash-3.2.aix6.1.ppc.rpm 
    ```

>![](public_sys-resources/icon-caution.gif) **注意：** 
>下载安装包时尽量选择低版本的，避免增加多余的依赖安装包。本文档只涉及必须的编译工具，相关的依赖需要自行下载。

## 5.3. 编译构建<a name="ZH-CN_TOPIC_0000002359943598"></a>

-   总体编译：包括编译和打包两个步骤。适合用在整体出包场景。
-   Agent和插件单独编译：仅包括编译步骤，适合在开发过程中使用，单独编译某个模块



### 5.3.1. 总体编译<a name="ZH-CN_TOPIC_0000002371366788"></a>

总体编译

1.  在开始AIX编译之前，需要设置以下环境变量

    ```
    export CC=/user/bin/gcc (需要根据环境实际情况单独设置)
    export CXX=/user/bin/g++ (需要根据环境实际情况单独设置)
    export OBJECT_MODE=64
    export CFLAGS="-maix64 -fPIC -pthread"
    export CXXFLAGS="-maix64 -fPIC -pthread"
    export LDFLAGS="-maix64"
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >export CC=/user/bin/gcc  设置C 编译器 \(CC\) 的路径。这样编译器将会使用 GCC 而不是系统默认的编译器。
    >可以使用**which gcc**来查看实际路径，然后将查出的路径赋值给环境变量CC。
    >export CXX=/user/bin/g++  设置 C++ 编译器 \(CXX\) 的路径，类似于 CC。
    >可以使用**which g++**来查看实际路径，然后将查出的路径赋值给环境变量CXX.

2.  在AIX编译机中执行以下编译命令

    ```
    mkdir -p /code/open-eBackup-bin
    bash /code/open-eBackup/build/build_open_source_agent.sh  -p <binary_path> -i <share_path>
    ```

    >![](public_sys-resources/icon-note.gif) **说明：** 
    >-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
    >-m 模块名称，默认为“all”，编译所有模块
    >-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径，如果使用本地二进制文件，则不需要设置本参数。
    >例：
    >```
    >bash /code/open-eBackup/build/build_open_source_agent.sh
    >bash /code/open-eBackup/build/build_open_source_agent.sh -i xx.xx.xx.xx:/code/open-eBackup-bin -p /code/open-eBackup-bin
    >```

    >![](public_sys-resources/icon-caution.gif) **注意：** 
    >在AIX系统中，编译动态库时会先生成 .a 文件，并将 .so 文件归档到这个 .a 文件中。如果进行多次编译，每次新的 .so 文件都会被添加到同一个 .a 文件中，这样会导致动态库的体积不断增大。因此，建议在每次重新编译时，清除之前的编译残留文件（例如：清理每个模块下的build-cmake文件夹中的旧文件），以避免动态库文件体积膨胀，保持编译环境的整洁和高效。

### 5.3.2. Agent和插件单独编译（分步编译或调测时使用，该步骤可跳过）<a name="ZH-CN_TOPIC_0000002404966453"></a>

>![](public_sys-resources/icon-note.gif) **说明：** 
>单独编译AIX的某个模块同样需要设置环境变量，设置步骤请参考**5.3.1**中的**步骤一**




#### 5.3.2.1. Agent编译<a name="ZH-CN_TOPIC_0000002371649210"></a>

Agent编译

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
bash /code/open-eBackup/build/build_open_source_agent.sh  -p <binary_path> -m agent -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译agent
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>bash /code/open-eBackup/build/build_open_source_agent.sh -m agent
>bash /code/open-eBackup/build/build_open_source_agent.sh  -p /code/open-eBackup-bin -m agent -i xx.xx.xx.xx:/code/open-eBackup-bin
>```
>AIX环境上单独编译agent模块后会生成一个agent小包，包的存放位置为share\_path/dependency/common/protectclient-AIX-ppc\_64.tar.xz

#### 5.3.2.2. 文件集编译<a name="ZH-CN_TOPIC_0000002405328745"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
bash /code/open-eBackup/build/build_open_source_agent.sh  -p <binary_path>  -m file -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译文件集
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>bash /code/open-eBackup/build/build_open_source_agent.sh -m file
>bash /code/open-eBackup/build/build_open_source_agent.sh -p /code/open-eBackup-bin -m file -i xx.xx.xx.xx:/code/open-eBackup-bin
>```
>AIX环境上单独编译文件集插件后会生成一个文件集插件AIX小包，包的存放位置为 share\_path/Plugins/AIX/FilePlugin\_ppc\_64.tar.xz

#### 5.3.2.3. 数据库插件编译<a name="ZH-CN_TOPIC_0000002405208869"></a>

执行如下命令编译

```
mkdir -p /code/open-eBackup-bin
bash /code/open-eBackup/build/build_open_source_agent.sh -p <binary_path> -m database -i <share_path>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>-p <binary\_path\>：<binary\_path\>二进制所存放路径，默认为与代码路径并列，且目录名称为open-eBackup-bin
>-m 模块名称，单独编译数据库插件
>-i <share\_path\>：<share\_path\>为共享路径，**xx.xx.xx.xx**请参考2.2章节步骤6记录的共享路径。
>例：
>```
>bash /code/open-eBackup/build/build_open_source_agent.sh -m database
>bash /code/open-eBackup/build/build_open_source_agent.sh -p /code/open-eBackup-bin -m database -i xx.xx.xx.xx:/code/open-eBackup-bin
>```
>AIX环境上单独编译数据库插件后会生成一个数据库插件AIX小包，包的存放位置为 share\_path/Plugins/AIX/GeneralDBPlugin\_ppc\_64.tar.xz

# 6. 软件大包构建<a name="ZH-CN_TOPIC_0000002366378540"></a>



## 6.1. 编译大包<a name="ZH-CN_TOPIC_0000002399858457"></a>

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
    如：sh package_open_source_final.sh /code /code/open-eBackup /code/open-eBackup-bin 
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

## 6.2. 软件签名（一体机部署模式必选，通用服务器部署模式跳过）<a name="ZH-CN_TOPIC_0000002366218668"></a>

执行如下命令签名软件包：

```
cd /code/open-eBackup/build
sh sign_open_source_package.sh <open-eBackup-package> <ROOT_KEY> <ROOT_CRT>
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>open-eBackup-package：open-eBackup的软件包名称
>ROOT\_KEY：证书秘钥
>ROOT\_CET：证书文件

# 7. jenkins流水线搭建<a name="ZH-CN_TOPIC_0000002411156966"></a>

>![](public_sys-resources/icon-note.gif) **说明：** 
>本章节主要介绍如何使用Jenkins来搭建软件出包流水线，关于环境准备问题可同时参考前面的章节来对编译环境进行配置。







## 7.1. jenkins环境准备<a name="ZH-CN_TOPIC_0000002410997078"></a>



### 7.1.1. jenkins服务准备<a name="ZH-CN_TOPIC_0000002414491912"></a>



#### 7.1.1.1. master服务部署<a name="ZH-CN_TOPIC_0000002417265008"></a>

1.  通过jenkins官方网站获取安装包，参考官方指导文档进行安装部署。
2.  设置默认语言格式为中文UTF-8

    ```
    echo 'LANG="zh_CN.UTF-8"' | sudo tee /etc/default/locale
    ```

>![](public_sys-resources/icon-note.gif) **说明：** 
>步骤2设置为后续执行回显中文日志打印需要。

#### 7.1.1.2. 插件配置<a name="ZH-CN_TOPIC_0000002450744009"></a>

必要插件清单：

```
git
Multijob plugin
Pipeline:job
SSH Agent
SSH Build Agents
SSH Credentials
Workspace Cleanup
Clone Workspace SCM Plug-in
Extended Choice Parameter Plug-In
```

### 7.1.2. 节点挂载配置<a name="ZH-CN_TOPIC_0000002414332080"></a>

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

4.  下载[open-eBackup-bin.tgz](https://support.huawei.com/carrier/navi?coltype=software#col=software&detailId=PBI1-263970951&path=PBI1-262732232/PBI1-262732236/PBI1-261607562/PBI1-251366310/PBI1-258115661)到当前目录并解压。

    ```
    tar -zxvf open-eBackup-bin.tgz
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




#### 7.1.2.1. linux节点<a name="ZH-CN_TOPIC_0000002450664141"></a>





##### 7.1.2.1.1. centos 6.10 x86<a name="ZH-CN_TOPIC_0000002417105160"></a>

1.  根据3.1.1章步骤准备镜像
2.  启动容器

    ```
    docker run -dti -p 445:445 -p 10033:22 --name=centos6_x86_build -v /usr1/workspace:/usr1/workspace -v /code/:/code --privileged szvecr02.his.huawei.com:80/ecr-build/oceanprotectx8000_centos6_x86_docker_img:20240419 /bin/bash -login
    ```

3.  进入容器内

    ```
    docker exec -it centos6_x86_build bash
    ```

4.  设置登录密码

    ```
    echo “root:admin123” | chpasswd
    ```

5.  设置ssh连接公私钥

    ```
    ssh-keygen -A
    ```

6.  设置sshd后台占用进程

    ```
    nohup /usr/sbin/sshd -D -e &
    ```

7.  在Jenkins上挂载节点

    ![](figures/zh-cn_image_0000002417198400.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>需要在宿主机上提前设置好共享。
>445端口：smb共享服务使用
>10033端口：jenkins挂载节点使用
>/usr1/workspace：编译工作目录
>/code：代码及二进制文件更新公用共享目录
>**重要：挂载节点需要安装java8以上版本**

##### 7.1.2.1.2. centos 7.6 x86<a name="ZH-CN_TOPIC_0000002417265012"></a>

1.  根据3.1.2章步骤准备镜像
2.  启动容器

    ```
    docker run -itd -p 445:445 -p 10033:22 --name=centos7_x86_build -v /usr1/workspace:/usr1/workspace -v /code:/code --privileged images:images_tag sleep infinity
    ```

3.  进入容器内

    ```
    docker exec -it centos7_x86_build bash
    ```

4.  设置登录密码

    ```
    echo “root:admin123” | chpasswd
    ```

5.  设置ssh连接公私钥

    ```
    ssh-keygen -A
    ```

6.  设置sshd后台占用进程

    ```
    nohup /usr/sbin/sshd -D -e &
    ```

7.  在Jenkins上挂载节点

    ![](figures/zh-cn_image_0000002419403618.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>需要在宿主机上提前设置好共享。
>**images:images\_tag：替换为相应的镜像**
>445端口：smb共享服务使用
>10033端口：jenkins挂载节点使用
>/usr1/workspace：编译工作目录
>/code：代码及二进制文件更新公用共享目录
>sleep infinity：容器防睡眠启动方式
>**重要：挂载节点需要安装java8以上版本**

##### 7.1.2.1.3. centos 7.6 arm<a name="ZH-CN_TOPIC_0000002450744013"></a>

1.  根据3.1.3章步骤准备镜像
2.  启动容器

    ```
    docker run -dit -p 445:445 -p 10035:22 --name=centos7_arm_build -v /usr1/workspace:/usr1/workspace -v /etc/yum:/etc/yum -v /code:/code --privileged images:images_tag sleep infinity
    ```

3.  进入容器内

    ```
    docker exec -it centos7_arm_build bash
    ```

4.  设置yum免https证书校验

    ```
    echo “sslverify=0” >> /etc/yum.conf
    ```

5.  使用yum安装openssh-server net-tools
6.  设置登录密码

    ```
    echo “root:admin123” | chpasswd
    ```

7.  设置ssh连接公私钥

    ```
    ssh-keygen -A
    ```

8.  设置sshd后台占用进程

    ```
    nohup /usr/sbin/sshd -D -e &
    ```

9.  在Jenkins上挂载节点

    ![](figures/zh-cn_image_0000002419566674.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>需要在宿主机上提前设置好共享。
>**images:images\_tag：替换为相应的镜像**
>445端口：smb共享服务使用
>10035端口：jenkins挂载节点使用
>/usr1/workspace：编译工作目录
>/code：代码及二进制文件更新公用共享目录
>sleep infinity：容器防睡眠启动方式
>**重要：挂载节点需要安装java8以上版本**

##### 7.1.2.1.4. openEuler 20.03 arm<a name="ZH-CN_TOPIC_0000002450664145"></a>

1.  根据3.1.4章步骤准备镜像
2.  启动容器

    ```
    docker run -itd --name=openeuler_arm_build -p 10033:22 -p 445:445 -v /code:/code/ -v /usr1/workspace:/usr1/workspace --privileged=true open-ebackup:openeuler20-arm  sleep infinity
    ```

3.  进入容器内

    ```
    docker exec -it openeuler_arm_build bash
    ```

4.  设置登录密码

    ```
    echo “root:admin123” | chpasswd
    ```

5.  设置ssh连接公私钥

    ```
    ssh-keygen -A
    ```

6.  设置sshd后台占用进程

    ```
    nohup /usr/sbin/sshd -D -e &
    ```

7.  在Jenkins上挂载节点

    ![](figures/zh-cn_image_0000002419568778.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>需要在宿主机上提前设置好共享。
>445端口：smb共享服务使用
>10033端口：jenkins挂载节点使用
>/usr1/workspace：编译工作目录
>/code：代码及二进制文件更新公用共享目录
>sleep infinity：容器防睡眠启动方式
>**重要：挂载节点需要安装java8以上版本**

#### 7.1.2.2. windows节点<a name="ZH-CN_TOPIC_0000002417105164"></a>

根据4.1章步骤准备环境

#### 7.1.2.3. aix节点<a name="ZH-CN_TOPIC_0000002417265016"></a>

根据5.1章步骤准备环境

>![](public_sys-resources/icon-note.gif) **说明：** 
>挂载节点依赖jdk8，请参考官方文档进行设置

## 7.2. Linux客户端流水线<a name="ZH-CN_TOPIC_0000002444436241"></a>

设置相应节点在jinkins流水线上的配置，以centos x86为例

1.设置产品信息，设置对应的编译环境

![](figures/zh-cn_image_0000002452972249.png)

2.Source Code Management，不涉及，设置为None

![](figures/zh-cn_image_0000002417004962.png)

3.在Build配置项中，配置运行的脚本

![](figures/zh-cn_image_0000002454040005.png)

```
#!/bin/bash

mkdir -p ${WORKSPACE}/open-eBackup | true
cp -rf /code/open-eBackup/ ${WORKSPACE}
cd ${WORKSPACE}/open-eBackup/build
sh build_open_source_agent.sh -p /code/open-eBackup-bin
```

## 7.3. Windows客户端流水线<a name="ZH-CN_TOPIC_0000002444596165"></a>

1. 设置对应的编译环境

![](figures/zh-cn_image_0000002450619273.png)

2. 设置源代码管理

使用Git对源代码进行管理，Repository URL设置为代码仓的克隆链接

![](figures/zh-cn_image_0000002452996329.png)

3. Build, 配置运行的脚本

![](figures/zh-cn_image_0000002420324908.png)

```
echo %WORKSPACE%
net use Y: \\xxx.xxx.xxx.xxx\code /u:root xxxxxx
dir Y:\open-eBackup-bin\ThirdParty\common
.\open-eBackup\build\package_open_source_agent.bat Y:\open-eBackup-bin
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>xxx.xxx.xxx.xxx：前面设置的共享目录ip
>xxxxxx：smb服务设置的密码

## 7.4. AIX客户端流水线<a name="ZH-CN_TOPIC_0000002411156974"></a>

1. 参数设置

![](figures/zh-cn_image_0000002420455276.png)

2. 设置对应的编译环境

![](figures/zh-cn_image_0000002420297056.png)

3. 代码管理，AIX不涉及

![](figures/zh-cn_image_0000002420457552.png)

4. 构建使用的参数和命令

![](figures/zh-cn_image_0000002453902613.png)

```
#!/bin/bash
set -x
bash
# (需要根据环境实际情况单独设置)
export CC=/user/bin/gcc 
export CXX=/user/bin/g++ 
export OBJECT_MODE=64
export CFLAGS="-maix64 -fPIC -pthread"
export CXXFLAGS="-maix64 -fPIC -pthread"
export LDFLAGS="-maix64"

cp /code/open_eBackup /code/open-eBackup-bin/ ${WORKSPACE}
cd ${WORKSPACE}
bash ${WORKSPACE}/open-eBackup/build/build_open_source_agent.sh  -p <binary_path> -i <share_path>
```

## 7.5. 软件大包流水线<a name="ZH-CN_TOPIC_0000002410997094"></a>

1.设置环境变量

![](figures/zh-cn_image_0000002450828877.png)

2. 设置对应的编译环境

![](figures/zh-cn_image_0000002419418684.png)

3. Build

![](figures/zh-cn_image_0000002420479400.png)

```
#!/bin/bash
set -ex
export Version=${Version}
export MS_IMAGE_TAG=${MS_IMAGE_TAG}
rm -rf ${WORKSPACE}/open-eBackup/*
cp -rf /code/open-eBackup ${WORKSPACE}/open-eBackup
cp -rf /code/bak/* /code/open-eBackup-bin/
cp -rf /code/openEuler.repo ${WORKSPACE}/open-eBackup/open-eBackup/src/Infrastructure_OM/ci/build/baseImage/dockerfiles/
export PATH='/usr/lib64/ccache:/code/open-eBackup-bin/nodejs//bin:/usr/lib/jvm/java-1.8.0-openjdk/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'

cd ${WORKSPACE}/open-eBackup/open-eBackup/build
sh package_open_source_agent.sh -p /code/open-eBackup-bin 
sh package_open_source_final.sh ${WORKSPACE} ${WORKSPACE}/open-eBackup/open-eBackup /code/open-eBackup-bin
```

## 7.6. 任务编排<a name="ZH-CN_TOPIC_0000002450744017"></a>

1.参数配置

字符串参数 Version、MS\_IMAGE\_TAG

多选参数

![](figures/zh-cn_image_0000002451150745.png)

2.任务配置

添加筛选项

![](figures/zh-cn_image_0000002451117529.png)

3.配置完后总流程结构

![](figures/zh-cn_image_0000002453961077.png)

# 8. FAQ<a name="ZH-CN_TOPIC_0000002383476677"></a>

