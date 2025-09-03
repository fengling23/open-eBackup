# 1. 简介<a name="ZH-CN_TOPIC_0000002408926482"></a>





## 1.1. 目的<a name="ZH-CN_TOPIC_0000002442445753"></a>

本文指导用户如何基于open-eBackup开源备份软件进行二次开发，其中包括：界面（GUI）、DataProtect Engine和ProtectAgent以及插件开发等部分。

## 1.2. 适用范围<a name="ZH-CN_TOPIC_0000002408926462"></a>

适用于企业或个人计划基于open-eBackup开源备份软件进行二次开发，扩展应用备份生态。

## 1.3. 软件架构介绍<a name="ZH-CN_TOPIC_0000002442325821"></a>

**图 1**  open-eBackup逻辑架构图<a name="fig6190555461"></a>  

![](figures/架构.png)

-   **生态接入层**，主要负责获取生态数据，并将数据写入备份介质。
    -   备份客户端插件框架，连接DataProtect Engine与备份插件的管理与交互规范。
    -   数据库插件框架，定义备份客户端与数据库备份插件的管理与交互规范。
    -   文件插件框架，定义备份客户端与文件备份插件的管理与交互规范。
    -   虚拟化插件框架，定义备份客户端与虚拟化插件的管理 与交互规范。
    -   大数据插件框架，定义备份客户端与大数据插件的管理与交互规范。

-   **备份特性层（DataProtect Engine），**主要负责配置保护策略，调度备份/恢复/复制/归档任务，向生态接入层发送备份任务，并监控任务执行状态，最终生成备份副本。
    -   生态接入控制，定义生态插件备份/恢复控制过程规范。
    -   统一备份控制，定义统一的备份任务运行过程规范。

-   **介质接入层（DataMover Engine），**主要负责统一各种类型的备份存储的接入以及管理，并将ProtectAgent写入的数据写入的各种类型的备份介质进行持久化。
    -   Replication，备份副本远程复制业务。
    -   Achive，备份副本归档业务。
    -   OSAC，统一存储接入控制模块，定义存储接入规范。
    -   OSAD，统一存储接入数据模块，定义数据访问规范。

**介质层\(DataEngabler Engine\)**，主要负责将备份数据再次进行增值利用，，如：对数据进行脱敏、勒索检测、AirGap隔离、以及对备份副本再次扫描，抽取元数据，提供检索服务等。

该模块与OceanProtect备份介质密不可分，需与OceanProtect备份介质绑定使用。

**系统管理（SystemManager）**，主要负责系统配置管理，如：用户管理、告警管理、证书管理以及集群管理等。

**基础设施（Infrastructure\)**，主要负责系统初始化、升级以及提供公共能力，如：数据库服务，Kafka消息服务，ElasticSearch服务，Zookeeper服务等。

## 1.4. 二次开发步骤介绍<a name="ZH-CN_TOPIC_0000002408766618"></a>

**图 1**  二次开发流程<a name="fig1993617355158"></a>  

![](figures/zh-cn_image_0000002408926546.png)

1.  界面插件开发，新增应用备份时，需要在界面上新增入口。
2.  控制面插件开发，新增应用备份时，需要在控制面新增插件，对界面参数的校验和控制逻辑的开发。
3.  数据面插件开发，新增应用备份时，需要在Agent侧新增插件，实现备份、恢复业务逻辑。

# 2. 界面开发指南（周杰）<a name="ZH-CN_TOPIC_0000002442445765"></a>





## 2.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002408766614"></a>

![](figures/zh-cn_image_0000002448115581.png)

GUI入口文件为index.html，html中渲染根组件app.component，根组件主要负责一些全局功能。

![](figures/zh-cn_image_0000002442445817.png)

功能页面都在console/src/app/business文件夹下，按照功能模块进行划分。

![](figures/zh-cn_image_0000002408766690.png)

国际化文件在src/assets/i18n中，代码中使用I18NService.get\('labelKey'\)实现中英文映射。

![](figures/zh-cn_image_0000002442445821.png)

GUI中添加一个应用时需要修改的文件比较多，首先需要做的是将新应用加入到下面几个全局配置文件中。

**protection.const.ts**

<a name="table18541181263717"></a>
<table><thead align="left"><tr id="row13541151223718"><th class="cellrowborder" valign="top" width="12.458754124587541%" id="mcps1.1.6.1.1"><p id="p135411312163713"><a name="p135411312163713"></a><a name="p135411312163713"></a>文件名称</p>
</th>
<th class="cellrowborder" valign="top" width="19.10808919108089%" id="mcps1.1.6.1.2"><p id="p135411512173713"><a name="p135411512173713"></a><a name="p135411512173713"></a>参数位置</p>
</th>
<th class="cellrowborder" valign="top" width="21.287871212878713%" id="mcps1.1.6.1.3"><p id="p7541112143713"><a name="p7541112143713"></a><a name="p7541112143713"></a>参数结构</p>
</th>
<th class="cellrowborder" valign="top" width="22.667733226677335%" id="mcps1.1.6.1.4"><p id="p9541131253717"><a name="p9541131253717"></a><a name="p9541131253717"></a>文件所在位置</p>
</th>
<th class="cellrowborder" valign="top" width="24.47755224477552%" id="mcps1.1.6.1.5"><p id="p1654121215374"><a name="p1654121215374"></a><a name="p1654121215374"></a>作用</p>
</th>
</tr>
</thead>
<tbody><tr id="row1454101223713"><td class="cellrowborder" valign="top" width="12.458754124587541%" headers="mcps1.1.6.1.1 "><p id="p1054171263715"><a name="p1054171263715"></a><a name="p1054171263715"></a>protection.const.ts</p>
</td>
<td class="cellrowborder" valign="top" width="19.10808919108089%" headers="mcps1.1.6.1.2 "><p id="p10541131293711"><a name="p10541131293711"></a><a name="p10541131293711"></a>ApplicationType</p>
<p id="p884414493816"><a name="p884414493816"></a><a name="p884414493816"></a>ResourceType</p>
<p id="p18541131212378"><a name="p18541131212378"></a><a name="p18541131212378"></a>ResourceSetType</p>
<p id="p354113122371"><a name="p354113122371"></a><a name="p354113122371"></a>APP_HOST_ICONS</p>
</td>
<td class="cellrowborder" valign="top" width="21.287871212878713%" headers="mcps1.1.6.1.3 "><p id="p145411712113716"><a name="p145411712113716"></a><a name="p145411712113716"></a>APP_HOST_ICONS = {</p>
<p id="p125411712133717"><a name="p125411712133717"></a><a name="p125411712133717"></a>id: string,</p>
<p id="p3541101243719"><a name="p3541101243719"></a><a name="p3541101243719"></a>label: string</p>
<p id="p6541312163713"><a name="p6541312163713"></a><a name="p6541312163713"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="22.667733226677335%" headers="mcps1.1.6.1.4 "><p id="p0541112113713"><a name="p0541112113713"></a><a name="p0541112113713"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/protection.const.ts</p>
</td>
<td class="cellrowborder" valign="top" width="24.47755224477552%" headers="mcps1.1.6.1.5 "><p id="p16541151210373"><a name="p16541151210373"></a><a name="p16541151210373"></a>资源大类配置文件，记录应用枚举。</p>
</td>
</tr>
</tbody>
</table>

```
// 应用类型
export enum ApplicationType {
  Fileset = 'Fileset',
}

// 资源大类
export enum ResourceType {
  FILESET = 'Fileset',
}

// 用于资源集的类型判断
export enum ResourceSetType {
  Fileset = 'Fileset',
}

// 资源类型和label映射
export const APP_HOST_ICONS = [
  {
    id: ApplicationType.Fileset,
    label: 'common_fileset_label'
  },
}

// 保护资源类型以及批量保护还是单个保护
// 这个枚举已经不怎么使用了，尽量使用DataMap映射为主
export enum ProtectResourceCategory {
  fileset,
  filesets,
}
```

**data-map.config.ts**

<a name="table35341721153919"></a>
<table><thead align="left"><tr id="row165341321143916"><th class="cellrowborder" valign="top" width="12.458754124587541%" id="mcps1.1.6.1.1"><p id="p175345212399"><a name="p175345212399"></a><a name="p175345212399"></a>文件名称</p>
</th>
<th class="cellrowborder" valign="top" width="19.10808919108089%" id="mcps1.1.6.1.2"><p id="p135341021163916"><a name="p135341021163916"></a><a name="p135341021163916"></a>参数位置</p>
</th>
<th class="cellrowborder" valign="top" width="21.287871212878713%" id="mcps1.1.6.1.3"><p id="p0534321113919"><a name="p0534321113919"></a><a name="p0534321113919"></a>参数结构</p>
</th>
<th class="cellrowborder" valign="top" width="22.667733226677335%" id="mcps1.1.6.1.4"><p id="p165345214391"><a name="p165345214391"></a><a name="p165345214391"></a>文件所在位置</p>
</th>
<th class="cellrowborder" valign="top" width="24.47755224477552%" id="mcps1.1.6.1.5"><p id="p17534621103916"><a name="p17534621103916"></a><a name="p17534621103916"></a>作用</p>
</th>
</tr>
</thead>
<tbody><tr id="row195341221183919"><td class="cellrowborder" valign="top" width="12.458754124587541%" headers="mcps1.1.6.1.1 "><p id="p14534112111393"><a name="p14534112111393"></a><a name="p14534112111393"></a>data-map.config.ts</p>
</td>
<td class="cellrowborder" valign="top" width="19.10808919108089%" headers="mcps1.1.6.1.2 "><p id="p1534202118394"><a name="p1534202118394"></a><a name="p1534202118394"></a>Resource_Type</p>
<p id="p1553482153917"><a name="p1553482153917"></a><a name="p1553482153917"></a>Job_Target_Type</p>
<p id="p353492193914"><a name="p353492193914"></a><a name="p353492193914"></a>Global_Search_Resource_Type</p>
<p id="p15349214392"><a name="p15349214392"></a><a name="p15349214392"></a>Application_Type</p>
</td>
<td class="cellrowborder" valign="top" width="21.287871212878713%" headers="mcps1.1.6.1.3 "><p id="p75341821143914"><a name="p75341821143914"></a><a name="p75341821143914"></a>{</p>
<p id="p11534142113911"><a name="p11534142113911"></a><a name="p11534142113911"></a>value: string</p>
<p id="p1853418213392"><a name="p1853418213392"></a><a name="p1853418213392"></a>label: string</p>
<p id="p15535621173913"><a name="p15535621173913"></a><a name="p15535621173913"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="22.667733226677335%" headers="mcps1.1.6.1.4 "><p id="p20535122173918"><a name="p20535122173918"></a><a name="p20535122173918"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/data-map.config.ts</p>
</td>
<td class="cellrowborder" valign="top" width="24.47755224477552%" headers="mcps1.1.6.1.5 "><p id="p19535152143914"><a name="p19535152143914"></a><a name="p19535152143914"></a>全局映射文件，记录着整个项目所有的枚举值。用于任务类型映射、资源类型映射等。</p>
<p id="p19535182133914"><a name="p19535182133914"></a><a name="p19535182133914"></a>会细分到一个资源类下面所有的资源类型。</p>
</td>
</tr>
</tbody>
</table>

```
Resource_Type: { // 资源类型
  fileset: {
    value: 'Fileset',
    label: 'common_fileset_label'
  },
}

Job_Target_Type: { // 任务类型
  Fileset: {
    value: 'Fileset',
    label: 'common_fileset_label'
  },
}

Global_Search_Resource_Type: { // 全局检索类型
  Fileset: {
    value: FilterType.Fileset,
    label: 'common_fileset_label'
  },
}

Application_Type: { // 资源大类
  Fileset: {
    value: ApplicationType.Fileset,
    label: 'common_fileset_label'
  },
}
```

**protect-config.ts**

<a name="table16141165517447"></a>
<table><thead align="left"><tr id="row1614135554420"><th class="cellrowborder" valign="top" width="12.458754124587541%" id="mcps1.1.6.1.1"><p id="p13141125534410"><a name="p13141125534410"></a><a name="p13141125534410"></a>文件名称</p>
</th>
<th class="cellrowborder" valign="top" width="19.10808919108089%" id="mcps1.1.6.1.2"><p id="p13141955144416"><a name="p13141955144416"></a><a name="p13141955144416"></a>参数位置</p>
</th>
<th class="cellrowborder" valign="top" width="21.287871212878713%" id="mcps1.1.6.1.3"><p id="p9141185517448"><a name="p9141185517448"></a><a name="p9141185517448"></a>参数结构</p>
</th>
<th class="cellrowborder" valign="top" width="22.667733226677335%" id="mcps1.1.6.1.4"><p id="p5141165534420"><a name="p5141165534420"></a><a name="p5141165534420"></a>文件所在位置</p>
</th>
<th class="cellrowborder" valign="top" width="24.47755224477552%" id="mcps1.1.6.1.5"><p id="p6141145516440"><a name="p6141145516440"></a><a name="p6141145516440"></a>作用</p>
</th>
</tr>
</thead>
<tbody><tr id="row914115551443"><td class="cellrowborder" valign="top" width="12.458754124587541%" headers="mcps1.1.6.1.1 "><p id="p814185574415"><a name="p814185574415"></a><a name="p814185574415"></a>protect-config.ts</p>
</td>
<td class="cellrowborder" valign="top" width="19.10808919108089%" headers="mcps1.1.6.1.2 "><p id="p19141165515441"><a name="p19141165515441"></a><a name="p19141165515441"></a>PROTECTION_CONFIG</p>
</td>
<td class="cellrowborder" valign="top" width="21.287871212878713%" headers="mcps1.1.6.1.3 "><p id="p414117554443"><a name="p414117554443"></a><a name="p414117554443"></a>{</p>
<p id="p414113557444"><a name="p414113557444"></a><a name="p414113557444"></a>[key:string]:{</p>
<p id="p414125544410"><a name="p414125544410"></a><a name="p414125544410"></a>steps: {component}[]</p>
<p id="p7141855104410"><a name="p7141855104410"></a><a name="p7141855104410"></a>}</p>
<p id="p18141155584419"><a name="p18141155584419"></a><a name="p18141155584419"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="22.667733226677335%" headers="mcps1.1.6.1.4 "><p id="p314105513446"><a name="p314105513446"></a><a name="p314105513446"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/protect-config.ts</p>
</td>
<td class="cellrowborder" valign="top" width="24.47755224477552%" headers="mcps1.1.6.1.5 "><p id="p214135564415"><a name="p214135564415"></a><a name="p214135564415"></a>资源类型和保护组件的映射，框架会根据应用类型找到对应的保护组件进行调用。</p>
</td>
</tr>
</tbody>
</table>

```
const BASIC_CONFIG = [
  {
    component: SelectSlaComponent
  }
];
[ProtectResourceCategory.fileset]: { // ProtectResourceCategory尽量不要再使用，使用DataMap替代
  steps: [
    {
      component: SelectFilesetListComponent // 通用组件
    },
    ...BASIC_CONFIG, // SLA列表，公用组件，只需加入这一行，不用做改动
    {
      component: FilesetAdvancedParameterComponent // 手动实现的高级参数组件
    }
  ]
},
[ProtectResourceCategory.filesets]: {
  steps: [
    {
      component: SelectFilesetListComponent
    },
    ...BASIC_CONFIG,
    {
      component: FilesetAdvancedParameterComponent
    }
  ]
},
```

效果如下图所示

![](figures/zh-cn_image_0000002408926538.png)

**permission.const.ts**

<a name="table11617123184517"></a>
<table><thead align="left"><tr id="row361720384519"><th class="cellrowborder" valign="top" width="12.458754124587541%" id="mcps1.1.6.1.1"><p id="p861710318454"><a name="p861710318454"></a><a name="p861710318454"></a>文件名称</p>
</th>
<th class="cellrowborder" valign="top" width="19.10808919108089%" id="mcps1.1.6.1.2"><p id="p261711311453"><a name="p261711311453"></a><a name="p261711311453"></a>参数位置</p>
</th>
<th class="cellrowborder" valign="top" width="21.287871212878713%" id="mcps1.1.6.1.3"><p id="p15617193194520"><a name="p15617193194520"></a><a name="p15617193194520"></a>参数结构</p>
</th>
<th class="cellrowborder" valign="top" width="22.667733226677335%" id="mcps1.1.6.1.4"><p id="p1061793174516"><a name="p1061793174516"></a><a name="p1061793174516"></a>文件所在位置</p>
</th>
<th class="cellrowborder" valign="top" width="24.47755224477552%" id="mcps1.1.6.1.5"><p id="p06175314452"><a name="p06175314452"></a><a name="p06175314452"></a>作用</p>
</th>
</tr>
</thead>
<tbody><tr id="row6617233454"><td class="cellrowborder" valign="top" width="12.458754124587541%" headers="mcps1.1.6.1.1 "><p id="p1617933456"><a name="p1617933456"></a><a name="p1617933456"></a>permission.const.ts</p>
</td>
<td class="cellrowborder" valign="top" width="19.10808919108089%" headers="mcps1.1.6.1.2 "><p id="p5617163174510"><a name="p5617163174510"></a><a name="p5617163174510"></a>RouterUrl</p>
<p id="p06171832450"><a name="p06171832450"></a><a name="p06171832450"></a>URL_PERMISSION</p>
</td>
<td class="cellrowborder" valign="top" width="21.287871212878713%" headers="mcps1.1.6.1.3 "><p id="p13617133184515"><a name="p13617133184515"></a><a name="p13617133184515"></a>Type = string</p>
</td>
<td class="cellrowborder" valign="top" width="22.667733226677335%" headers="mcps1.1.6.1.4 "><p id="p186181033454"><a name="p186181033454"></a><a name="p186181033454"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/permission.const.ts</p>
</td>
<td class="cellrowborder" valign="top" width="24.47755224477552%" headers="mcps1.1.6.1.5 "><p id="p1261814310450"><a name="p1261814310450"></a><a name="p1261814310450"></a>路由映射文件，可以对不同的角色配置不同的权限。</p>
</td>
</tr>
</tbody>
</table>

```
ProtectionFileService = '/protection/file-service', // 保护->文件系统
ProtectionHostAppFilesetTemplate = '/protection/file-service/fileset-template', // 保护->文件系统->文件集

ExploreCopyDataFileService = '/explore/copy-data/file-service', // 数据利用->文件系统
ExploreCopyDataFileset = '/explore/copy-data/file-service/fileset', // 数据利用->文件系统->文件集
ExploreLiveMountApplicationFileset = '/explore/live-mounts/application/fileset',// 数据利用->即时挂载->文件集
```

**resource-catalogs.const.ts**

<a name="table841111518457"></a>
<table><thead align="left"><tr id="row194111115164517"><th class="cellrowborder" valign="top" width="12.458754124587541%" id="mcps1.1.6.1.1"><p id="p541181517454"><a name="p541181517454"></a><a name="p541181517454"></a>文件名称</p>
</th>
<th class="cellrowborder" valign="top" width="19.10808919108089%" id="mcps1.1.6.1.2"><p id="p20411161515458"><a name="p20411161515458"></a><a name="p20411161515458"></a>参数位置</p>
</th>
<th class="cellrowborder" valign="top" width="21.287871212878713%" id="mcps1.1.6.1.3"><p id="p1841120151459"><a name="p1841120151459"></a><a name="p1841120151459"></a>参数结构</p>
</th>
<th class="cellrowborder" valign="top" width="22.667733226677335%" id="mcps1.1.6.1.4"><p id="p141111154455"><a name="p141111154455"></a><a name="p141111154455"></a>文件所在位置</p>
</th>
<th class="cellrowborder" valign="top" width="24.47755224477552%" id="mcps1.1.6.1.5"><p id="p18411191516451"><a name="p18411191516451"></a><a name="p18411191516451"></a>作用</p>
</th>
</tr>
</thead>
<tbody><tr id="row1041161515458"><td class="cellrowborder" valign="top" width="12.458754124587541%" headers="mcps1.1.6.1.1 "><p id="p18411515164519"><a name="p18411515164519"></a><a name="p18411515164519"></a>resource-catalogs.const.ts</p>
</td>
<td class="cellrowborder" valign="top" width="19.10808919108089%" headers="mcps1.1.6.1.2 "><p id="p14411815154518"><a name="p14411815154518"></a><a name="p14411815154518"></a>RESOURCE_CATALOGS</p>
</td>
<td class="cellrowborder" valign="top" width="21.287871212878713%" headers="mcps1.1.6.1.3 "><p id="p1241151514519"><a name="p1241151514519"></a><a name="p1241151514519"></a>{</p>
<p id="p44111515114514"><a name="p44111515114514"></a><a name="p44111515114514"></a>catalog_name: string,</p>
<p id="p1941161534517"><a name="p1941161534517"></a><a name="p1941161534517"></a>show: boolean</p>
<p id="p141161519458"><a name="p141161519458"></a><a name="p141161519458"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="22.667733226677335%" headers="mcps1.1.6.1.4 "><p id="p74111515114514"><a name="p74111515114514"></a><a name="p74111515114514"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/resource-catalogs.const.ts</p>
</td>
<td class="cellrowborder" valign="top" width="24.47755224477552%" headers="mcps1.1.6.1.5 "><p id="p24111115174518"><a name="p24111115174518"></a><a name="p24111115174518"></a>资源目录，记录资源大类下的所有子资源，控制应用是否在页面上展示。</p>
</td>
</tr>
</tbody>
</table>

```
export const RESOURCE_CATALOGS = [
  {
    catalog_name: CatalogName.HostApps,
    show: true,
    children: [
      {
        catalog_name: DataMap.Resource_Type.fileset.value,
        show: true
      },
   ]
}
```

**app-utils.service.ts**

<a name="table8400141319110"></a>
<table><thead align="left"><tr id="row84017139110"><th class="cellrowborder" valign="top" width="12.458754124587541%" id="mcps1.1.6.1.1"><p id="p3401213617"><a name="p3401213617"></a><a name="p3401213617"></a>文件名称</p>
</th>
<th class="cellrowborder" valign="top" width="19.10808919108089%" id="mcps1.1.6.1.2"><p id="p184011613812"><a name="p184011613812"></a><a name="p184011613812"></a>参数位置</p>
</th>
<th class="cellrowborder" valign="top" width="21.287871212878713%" id="mcps1.1.6.1.3"><p id="p1524416251615"><a name="p1524416251615"></a><a name="p1524416251615"></a>参数结构</p>
</th>
<th class="cellrowborder" valign="top" width="22.667733226677335%" id="mcps1.1.6.1.4"><p id="p040171313115"><a name="p040171313115"></a><a name="p040171313115"></a>文件所在位置</p>
</th>
<th class="cellrowborder" valign="top" width="24.47755224477552%" id="mcps1.1.6.1.5"><p id="p64013131210"><a name="p64013131210"></a><a name="p64013131210"></a>作用</p>
</th>
</tr>
</thead>
<tbody><tr id="row96378455614"><td class="cellrowborder" valign="top" width="12.458754124587541%" headers="mcps1.1.6.1.1 "><p id="p32121319145610"><a name="p32121319145610"></a><a name="p32121319145610"></a>app-utils.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="19.10808919108089%" headers="mcps1.1.6.1.2 "><p id="p1995812615710"><a name="p1995812615710"></a><a name="p1995812615710"></a>getApplicationConfig</p>
</td>
<td class="cellrowborder" valign="top" width="21.287871212878713%" headers="mcps1.1.6.1.3 "><p id="p107601521389"><a name="p107601521389"></a><a name="p107601521389"></a>{</p>
<p id="p107601721582"><a name="p107601721582"></a><a name="p107601721582"></a>id: string; // 应用id</p>
<p id="p2760829810"><a name="p2760829810"></a><a name="p2760829810"></a>slaId: ApplicationType; // sla id</p>
<p id="p5760182486"><a name="p5760182486"></a><a name="p5760182486"></a>key: (string)[];// 应用下拥有的资源子类</p>
<p id="p77604213814"><a name="p77604213814"></a><a name="p77604213814"></a>hide: boolean;// 是否展示应用</p>
<p id="p2076011213813"><a name="p2076011213813"></a><a name="p2076011213813"></a>label: any; // 应用展示在界面的名称</p>
<p id="p14760221984"><a name="p14760221984"></a><a name="p14760221984"></a>prefix: string; // 应用图标内容</p>
<p id="p107601824818"><a name="p107601824818"></a><a name="p107601824818"></a>color: string; // 应用图标颜色</p>
<p id="p476092585"><a name="p476092585"></a><a name="p476092585"></a>protected_count: number; // 应用下被保护的资源总数</p>
<p id="p12760192386"><a name="p12760192386"></a><a name="p12760192386"></a>count: number; // 应用下的资源总数</p>
<p id="p107601529819"><a name="p107601529819"></a><a name="p107601529819"></a>protectionUrl: RouterUrl; // 保护路由</p>
<p id="p1176072385"><a name="p1176072385"></a><a name="p1176072385"></a>copyUrl: RouterUrl; // 备份副本路由</p>
<p id="p076082483"><a name="p076082483"></a><a name="p076082483"></a>resourceSetType: ResourceSetType; // RBAC资源集资源大类</p>
<p id="p5187162019231"><a name="p5187162019231"></a><a name="p5187162019231"></a>resType: string; // RBAC资源集资源子类</p>
<p id="p1922518453203"><a name="p1922518453203"></a><a name="p1922518453203"></a>tabs?:</p>
<p id="p1119419184224"><a name="p1119419184224"></a><a name="p1119419184224"></a>({ resType: string; label: string})[] // RBAC资源集应用tab</p>
<p id="p97601321489"><a name="p97601321489"></a><a name="p97601321489"></a>jobTargetType: (string)[]; // 应用下能触发任务的资源类型</p>
<p id="p1076015210819"><a name="p1076015210819"></a><a name="p1076015210819"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="22.667733226677335%" headers="mcps1.1.6.1.4 "><p id="p16381046568"><a name="p16381046568"></a><a name="p16381046568"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/services/app-utils.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="24.47755224477552%" headers="mcps1.1.6.1.5 "><p id="p26388465618"><a name="p26388465618"></a><a name="p26388465618"></a>记录着应用的全局数据，例如资源总数、被保护总数，资源下拥有的子类等信息。</p>
</td>
</tr>
</tbody>
</table>

```
{
  id: 'fileset', // 应用id，只用与前端区分应用，前端自定义即可
  slaId: ApplicationType.Fileset, // SLA ID 需要和后端保持一致
  key: DataMap.Resource_Type.fileset.value, // 应用下拥有的资源子类
  hide: !includes(items, ApplicationType.Fileset), // 是否在页面上展示该应用
  label: this.i18n.get('common_fileset_label'), // 应用在界面上展示的名称
  prefix: 'F', // 应用图标中的字母
  color: '#EBAA44', // 应用图标颜色
  protected_count: 0, // 应用被保护的资源数
  count: 0, // 应用资源总数
  protectionUrl: RouterUrl.ProtectionHostAppFilesetTemplate, // 保护URL
  copyUrl: RouterUrl.ExploreCopyDataFileset, // 数据利用副本URL
  livemountUrl: RouterUrl.ExploreLiveMountApplicationFileset, // 即时挂载URL
  antiUrl: RouterUrl.ExploreAntiApplicationFileset, // 防勒索URL
  tabs: [ // RBAC资源集tab切换
    {
      label: this.i18n.get('common_fileset_label'),
      resType: DataMap.Resource_Type.fileset.value
    },
    {
      label: this.i18n.get('common_template_label'),
      resType: 'filesetTemplate'
    }
  ],
  resourceSetType: ResourceSetType.Fileset, // RBAC资源集应用类型
  jobTargetType: [DataMap.Job_Target_Type.Fileset.value] // 分布式支持的任务类型
},
```

## 2.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002442325789"></a>




### 2.2.1. 资源接入<a name="ZH-CN_TOPIC_0000002408766642"></a>

1.  将应用类型加入到上面提到的全局文件中，在protection文件夹中，创建应用组件，如filesetcomponent。
2.  修改app.component.ts，在保护、数据利用、即时挂载模块的routerLink中加入路由，目的是为了激活侧边菜单栏，点到对应路由时，菜单自动展开激活。

    ```
    {
      id: 'file-service',
      label: this.i18n.get('common_file_systems_label'),
      routerLink: RouterUrl.ProtectionFileService,
      childrenLink: [
        RouterUrl.ProtectionHostAppFilesetTemplate
      ]
    }
    
    {
      id: 'copy-file-service',
      label: this.i18n.get('common_file_systems_label'),
      routerLink: '/explore/copy-data/file-service',
      childrenLink: [
        RouterUrl.ExploreCopyDataFileset,
       ]
    }
    
    {
      id: 'live-mount-app',
      label: this.i18n.get('common_application_type_label'),
      routerLink: RouterUrl.ExploreLiveMountApplication,
      childrenLink: [
        RouterUrl.ExploreLiveMountApplicationFileset,
      ]
    },
    ```

3.  修改file-service-routing.module.ts，加入新的新路由。

    ```
    {
      path: 'fileset-template',
      loadChildren: () =>
        import(
          '../host-app/fileset/fileset-template-list/fileset-template-list.module'
        ).then(mod => mod.FilesetTemplateListModule),
      canActivateChild: [RedirectGuard]
    },
    ```

4.  在fileset组件中，可以调用公用组件aui-database-template，传入configParams，格式如下。由于代码中的文件集是早期开发的，所以代码有些冗余，后续除虚拟化、云平台以外的应用，都可以使用aui-database-template组件。该组件封装了常用的表格操作，表格头，保护，恢复等功能，所以直接调用。

    ```
    export interface TemplateParams {
      activeIndex: string; // 资源类型
      tableCols: string[]; // 基本信息
      tableOpts: string[]; // 基本操作
      registerComponent?: any; // 注册组件
    }
    ```

    ```
    <div class="aui-fullpage">
      <div class="aui-block aui-paginator-container">
        <lv-tabs [(lvActiveIndex)]="activeIndex" class="aui-tab">
          <lv-tab lvTitle="{{ 文件集| i18n }}" [lvId]="'fileset'">
            <ng-template lv-tab-lazy>
              <aui-database-template [configParams]="filesetConfig"></aui-database-template>
            </ng-template>
          </lv-tab>
          <lv-tab lvTitle="{{ 模板| i18n }}" [lvId]="'template'">
            <ng-template lv-tab-lazy>
              <aui-database-template [configParams]="templateConfig"></aui-database-template>
            </ng-template>
          </lv-tab>
        </lv-tabs>
      </div>
    </div>
    ```

    ```
    // 以下内容写在对应组件的component.ts中
    export class TdsqlComponent implements OnInit {
      activeIndex = 'fileset'; // 默认选中文件集
      filesetConfig;
      templateConfig;
      constructor() {}
      ngOnInit() {
        this.filesetConfig = {
          activeIndex: DataMap.Resource_Type.tdsqlCluster.value,
          tableCols: [ // 表格需要展示的列
            'uuid',
            'name',
            'linkStatus',
            'environmentName',
            'endpoint',
            'os_type',
            'sla_name',
            'sla_compliance',
            'protectionStatus',
            'authorizedUser',
            'operation'
          ],
          tableOpts: [ // 表格支持的操作
            'register', // 注册
            'protect', // 保护
            'modifyProtect',// 修改保护
            'removeProtection',// 移除保护
            'activeProtection', // 激活保护
            'deactiveProtection', // 禁用保护
            'recovery', // 恢复
            'manualBackup', // 手动备份
            'modify',// 修改资源
            'modifyUser',// 修改所属用户
            'deleteResource' // 删除资源
          ]
          registerComponent: RegisterComponent // 如果应用支持注册功能，这里就需要传入一个组件
        };
    
    }
    ```

    aui-database-template中getProtectType函数注意需要按需适配，默认返回的是GeneralDB。

5.  创建一个注册组件RegisterComponent，组件中需要实现onOK函数。

    ```
    onOK(): Observable<void> {
      return new Observable<void>((observer: Observer<void>) => {
        if (this.formGroup.invalid) {
          return;
        }
        const params = this.getParams(); // getParams函数中构造请求参数
        if (this.rowData) { // 修改资源
          this.protectedResourceApiService
            .UpdateResource({
              resourceId: this.rowData.uuid,
              UpdateResourceRequestBody: params
            })
            .subscribe({
              next: res => {
                observer.next();
                observer.complete();
              },
              error: err => {
                observer.error(err);
                observer.complete();
              }
            });
        } else { // 注册资源
          this.protectedResourceApiService
            .CreateResource({
              CreateResourceRequestBody: params
            })
            .subscribe({
              next: res => {
                cacheGuideResource(res);
                observer.next();
                observer.complete();
              },
              error: err => {
                observer.error(err);
                observer.complete();
              }
            });
        }
      });
    }
    ```

**表 1** **资源注册接口介绍**

<a name="table8400141319110"></a>
<table><thead align="left"><tr id="row84017139110"><th class="cellrowborder" valign="top" width="19.97%" id="mcps1.2.5.1.1"><p id="p3401213617"><a name="p3401213617"></a><a name="p3401213617"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="29.049999999999997%" id="mcps1.2.5.1.2"><p id="p184011613812"><a name="p184011613812"></a><a name="p184011613812"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="24.490000000000002%" id="mcps1.2.5.1.3"><p id="p040171313115"><a name="p040171313115"></a><a name="p040171313115"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="26.490000000000002%" id="mcps1.2.5.1.4"><p id="p64013131210"><a name="p64013131210"></a><a name="p64013131210"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2401131317111"><td class="cellrowborder" valign="top" width="19.97%" headers="mcps1.2.5.1.1 "><p id="p114011513912"><a name="p114011513912"></a><a name="p114011513912"></a>RegisterService.register</p>
</td>
<td class="cellrowborder" valign="top" width="29.049999999999997%" headers="mcps1.2.5.1.2 "><pre class="screen" id="screen17690174163212"><a name="screen17690174163212"></a><a name="screen17690174163212"></a><span>interface </span><span>RegisterParams </span><span>{</span>
  <span>subType</span><span>: </span><span>any</span><span>;</span> <span>// 资源类型</span>
  <span>component</span><span>: </span><span>any</span><span>;</span> <span>// 注册组件，里面实现表单功能</span>
  <span>refreshData</span><span>: </span><span>() </span><span>=</span><span>&gt;</span> <span>any</span><span>;</span> <span>// 注册完成后刷新数据</span>
  <span>refreshDetail</span><span>: </span><span>(</span>item<span>) </span><span>=</span><span>&gt;</span> <span>any</span><span>;</span> <span>// 注册完成后刷新资源资源详情</span>
  <span>rowData</span><span>?: </span><span>any</span><span>;</span> <span>// 修改资源时，传入数据</span>
<span>}</span></pre>
</td>
<td class="cellrowborder" valign="top" width="24.490000000000002%" headers="mcps1.2.5.1.3 "><p id="p240119137113"><a name="p240119137113"></a><a name="p240119137113"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/services/register.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="26.490000000000002%" headers="mcps1.2.5.1.4 "><p id="p1140119131316"><a name="p1140119131316"></a><a name="p1140119131316"></a>以抽屉的方式打开传入的注册组件，然后调用组件内的onOK函数。</p>
<p id="p12605164912449"><a name="p12605164912449"></a><a name="p12605164912449"></a></p>
<p id="p014365154419"><a name="p014365154419"></a><a name="p014365154419"></a></p>
</td>
</tr>
<tr id="row19690229122312"><td class="cellrowborder" valign="top" width="19.97%" headers="mcps1.2.5.1.1 "><p id="p296593702320"><a name="p296593702320"></a><a name="p296593702320"></a>ProtectedEnvironmentApiService.RegisterProtectedEnviroment</p>
</td>
<td class="cellrowborder" valign="top" width="29.049999999999997%" headers="mcps1.2.5.1.2 "><pre class="screen" id="screen574995917297"><a name="screen574995917297"></a><a name="screen574995917297"></a><span>interface </span><span>Authentication</span><span>{</span>
  <span>/**</span>
<span>   * </span><span>使用用户名密码认证时该字段填用户名，使用</span><span>AK/SK</span><span>认证时该字段填充</span><span>AK</span>
<span>   */</span>
  <span>authKey</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>使用用户名密码认证时该字段填密码，使用</span><span>AK/SK</span><span>认证时该字段填充</span><span>SK</span>
<span>   */</span>
  <span>authPwd</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>认证扩展信息，使用其他方式认证时，认证信息放在扩展该字段里。</span>
<span>   */</span>
  <span>extendInfo</span><span>?: </span><span>{</span><span>[</span><span>key</span><span>: </span><span>string</span><span>]</span><span>: </span><span>string</span><span>}</span><span>;</span>
<span>}</span>

<span>interface </span><span>RegisterProtectedEnvironmentRequest </span><span>{</span>

  <span>/**</span>
<span>   * </span><span>环境认证信息</span>
   <span>*/</span>
  <span>auth</span><span>?: </span><span>Authentication</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>依赖参数，依赖其他资源</span>
   <span>*/</span>
  <span>dependencies</span><span>?: </span><span>{</span><span>[</span><span>key</span><span>: </span><span>string</span><span>]</span><span>: </span><span>Array</span><span>&lt;</span><span>{}</span><span>&gt;</span><span>}</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的</span><span>IP</span><span>地址或域名</span>
   <span>*/</span>
  <span>endpoint</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境扩展参数，存放不同环境的自定义扩展属性。</span>

<span>   */</span>
  <span>extendInfo</span><span>?: </span><span>{</span><span>[</span><span>key</span><span>: </span><span>string</span><span>]</span><span>: </span><span>string</span><span>}</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>受保护环境名称</span>
   <span>*/</span>
  <span>name</span><span>: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的操作系统</span>
   <span>*/</span>
  <span>osType</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的密码</span>
   <span>*/</span>
  <span>password</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的接入端口</span>
   <span>*/</span>
  <span>port</span><span>?: </span><span>number</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>自动扫描时间间隔，单位是秒</span>
   <span>*/</span>
  <span>scanInterval</span><span>?: </span><span>number</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的子类型</span>
   <span>*/</span>
  <span>subType</span><span>: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的类型</span>
   <span>*/</span>
  <span>type</span><span>: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的用户名</span>
   <span>*/</span>
  <span>username</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>环境的版本</span>
   <span>*/</span>
  <span>version</span><span>?: </span><span>string</span><span>;</span>
<span>}</span></pre>
</td>
<td class="cellrowborder" valign="top" width="24.490000000000002%" headers="mcps1.2.5.1.3 "><p id="p269018294233"><a name="p269018294233"></a><a name="p269018294233"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/protected-environment-api.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="26.490000000000002%" headers="mcps1.2.5.1.4 "><p id="p56901529162315"><a name="p56901529162315"></a><a name="p56901529162315"></a>注册受保护的环境，修改保护环境时调用ProtectedEnvironmentApiService.</p>
<p id="p42911456164814"><a name="p42911456164814"></a><a name="p42911456164814"></a>UpdateProtectedEnvironment，传递被修改资源uuid</p>
</td>
</tr>
<tr id="row13424165611230"><td class="cellrowborder" valign="top" width="19.97%" headers="mcps1.2.5.1.1 "><p id="p12295135720235"><a name="p12295135720235"></a><a name="p12295135720235"></a>ProtectedResourceApiService.CreateResource</p>
</td>
<td class="cellrowborder" valign="top" width="29.049999999999997%" headers="mcps1.2.5.1.2 "><pre class="screen" id="screen188442049142715"><a name="screen188442049142715"></a><a name="screen188442049142715"></a><span>interface </span><span>Authentication</span><span>{</span>
  <span>/**</span>
<span>   * </span><span>使用用户名密码认证时该字段填用户名，使用</span><span>AK/SK</span><span>认证时该字段填充</span><span>AK</span>
<span>   */</span>
  <span>authKey</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>使用用户名密码认证时该字段填密码，使用</span><span>AK/SK</span><span>认证时该字段填充</span><span>SK</span>
<span>   */</span>
  <span>authPwd</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>认证扩展信息，使用其他方式认证时，认证信息放在扩展该字段里。</span>
<span>   */</span>
  <span>extendInfo</span><span>?: </span><span>{</span><span>[</span><span>key</span><span>: </span><span>string</span><span>]</span><span>: </span><span>string</span><span>}</span><span>;</span>
<span>}</span>

<span>interface </span><span>ProtectedResourceRequest</span><span>{</span>
  <span>auth</span><span>?: </span><span>Authentication</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>证书文件的文本内容内容</span>
   <span>*/</span>
  <span>certContent</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>资源扩展属性</span>
   <span>*/</span>
  <span>extendInfo</span><span>?: </span><span>{</span><span>[</span><span>key</span><span>: </span><span>string</span><span>]</span><span>: </span><span>string</span><span>}</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>资源名称</span>
   <span>*/</span>
  <span>name</span><span>: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>父资源</span><span>ID</span>
<span>   */</span>
  <span>parentUuid</span><span>: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>资源路径</span>
   <span>*/</span>
  <span>path</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>资源子类型</span>
   <span>*/</span>
  <span>subType</span><span>: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>资源主类型</span>
   <span>*/</span>
  <span>type</span><span>: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>资源</span><span>uuid</span>
<span>   */</span>
  <span>uuid</span><span>?: </span><span>string</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>资源的版本</span>
   <span>*/</span>
  <span>version</span><span>?: </span><span>string</span><span>;</span>
<span>}</span></pre>
</td>
<td class="cellrowborder" valign="top" width="24.490000000000002%" headers="mcps1.2.5.1.3 "><p id="p24251656202317"><a name="p24251656202317"></a><a name="p24251656202317"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/protected-resource-api.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="26.490000000000002%" headers="mcps1.2.5.1.4 "><p id="p1998818571292"><a name="p1998818571292"></a><a name="p1998818571292"></a>创建资源，修改资源时调用ProtectedResourceApiService.</p>
<p id="p93624917321"><a name="p93624917321"></a><a name="p93624917321"></a>UpdateResource，传递被修改资源uuid和要更新的内容key-value映射。</p>
</td>
</tr>
</tbody>
</table>

```
{ // 资源注册参数
  "name": "test2222",
  "parentUuid": "072c1c8f-da7c-3778-92f6-1a6f901df928",
  "type": "Fileset",
  "subType": "Fileset",
  "extendInfo": {
    "paths": "[{\"name\":\"C:\\\\BOOTNXT\"}]",
    "filters": "[]",
    "is_OS_backup": false
  }
}
```

### 2.2.2. 备份<a name="ZH-CN_TOPIC_0000002442325825"></a>

1.  app-utils.service.ts和resource-catalogs.const.ts中添加应用后，SLA创建界面会出现该应用。SLA相关的配置在policy/sla/文件夹下。

    ```
    specified-archival-policy // 归档配置 SLA中归档计划配置，可以配置归档计划
    specified-backup-policy // 备份配置 SLA中备份计划配置，可以配置支持的备份方式和计划以及备份高级参数。
    specified-replication-policy // 复制配置 SLA复制计划配置，可以配置复制策略
    ```

2.  应用支持的SLA类型在select-sla.component.ts中进行配置

    ```
    // 匹配到文件集后 ，保护界面接口会调用v1/sla接口查询文件集的SLA
    if (
      includes([DataMap.Resource_Type.fileset.value], this.subResourceType)
    ) {
      this.applications = [DataMap.Resource_Type.fileset.value];
    }
    ```

    ![](figures/zh-cn_image_0000002408766694.png)

3.  protect-config.ts中记录保护应用时支持的配置

    ```
    const BASIC_CONFIG = [
      {
        component: SelectSlaComponent
      }
    ];
    [ProtectResourceCategory.fileset]: { // ProtectResourceCategory尽量不要再使用，使用DataMap替代
      steps: [
        {
          component: SelectFilesetListComponent // 通用组件，作用是界面提示当前选中的资源
        },
        ...BASIC_CONFIG, // SLA列表，公用组件，只需加入这一行，不用做改动
        {
          component: FilesetAdvancedParameterComponent // 手动实现的高级参数组件
        }
      ]
    },
    ```

    ![](figures/zh-cn_image_0000002442445825.png)

4.  SLA配置后，继续修改take-manual-backup.component.ts，在actios中添加应用支持的备份类型。

    ```
    [DataMap.Resource_Type.fileset.value]: [
      {
        id: PolicyAction.FULL,
        label: this.i18n.get('common_full_backup_label')
      },
      {
        id: PolicyAction.PERMANENT,
        label: this.i18n.get('common_permanent_backup_label')
      }
    ],
    ```

    配置完后点击手动备份可以看到支持的保护策略

    ![](figures/zh-cn_image_0000002442325885.png)

**表 1** **保护接口介绍**

<a name="table439042215720"></a>
<table><thead align="left"><tr id="row93902224576"><th class="cellrowborder" valign="top" width="19.96%" id="mcps1.2.5.1.1"><p id="p17390152215572"><a name="p17390152215572"></a><a name="p17390152215572"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="29.060000000000002%" id="mcps1.2.5.1.2"><p id="p9390142235719"><a name="p9390142235719"></a><a name="p9390142235719"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="24.490000000000002%" id="mcps1.2.5.1.3"><p id="p639062210579"><a name="p639062210579"></a><a name="p639062210579"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="26.490000000000002%" id="mcps1.2.5.1.4"><p id="p11390112295712"><a name="p11390112295712"></a><a name="p11390112295712"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row5390422125720"><td class="cellrowborder" valign="top" width="19.96%" headers="mcps1.2.5.1.1 "><p id="p154501056257"><a name="p154501056257"></a><a name="p154501056257"></a>projectedObjectApiService.batchCreateV1ProtectedObjectsBatchPost</p>
</td>
<td class="cellrowborder" valign="top" width="29.060000000000002%" headers="mcps1.2.5.1.2 "><pre class="screen" id="screen2098916513277"><a name="screen2098916513277"></a><a name="screen2098916513277"></a><span>{</span>

  <span>/**</span>
<span>   * </span><span>扩展属性</span>
   <span>*/</span>
  <span>ext_parameters</span><span>?: </span><span>BaseExtParam</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>绑定</span><span>SLA</span><span>成功后执行的操作</span>
   <span>*/</span>
  <span>post_action</span><span>?: </span><span>ProtectPostAction</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>保护的资源列表</span>
   <span>*/</span>
  <span>resources</span><span>: </span><span>Array</span><span>&lt;</span><span>ProtectResource</span><span>&gt;</span><span>;</span>

  <span>/**</span>
<span>   * </span><span>关联的</span><span>SLA ID</span>
<span>   */</span>
  <span>sla_id</span><span>: </span><span>string</span><span>;</span>
<span>}</span></pre>
</td>
<td class="cellrowborder" valign="top" width="24.490000000000002%" headers="mcps1.2.5.1.3 "><p id="p1597020918133"><a name="p1597020918133"></a><a name="p1597020918133"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/projected-object-api.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="26.490000000000002%" headers="mcps1.2.5.1.4 "><p id="p29726188135"><a name="p29726188135"></a><a name="p29726188135"></a>调用PM接口下发保护任务</p>
</td>
</tr>
</tbody>
</table>

```
{ // 资源保护参数
  "name": "ytt",
  "resources": [
    {
      "resource_id": "e2723c23029c4f5bac24b52098f5a624"
    }
  ],
  "sla_id": "e48024b2-0a8b-41b5-9580-516a4844c6db",
  "ext_parameters": { // 高级参数，框架以外的参数都通过ext_parameters传递
    "channels": 1,
    "consistent_backup": true,
    "cross_file_system": true,
    "backup_nfs": false,
    "backup_smb": true,
    "sparse_file_detection": false,
    "backup_continue_with_files_backup_failed": true,
    "small_file_aggregation": false,
    "snapshot_size_percent": 5,
    "backup_res_auto_index": false,
    "enable_security_archive": false
  },
  "post_action": "BACKUP"
}
```

**表 2** **备份接口介绍**

<a name="table8400141319110"></a>
<table><thead align="left"><tr id="row84017139110"><th class="cellrowborder" valign="top" width="19.96%" id="mcps1.2.5.1.1"><p id="p3401213617"><a name="p3401213617"></a><a name="p3401213617"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="29.060000000000002%" id="mcps1.2.5.1.2"><p id="p184011613812"><a name="p184011613812"></a><a name="p184011613812"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="24.490000000000002%" id="mcps1.2.5.1.3"><p id="p040171313115"><a name="p040171313115"></a><a name="p040171313115"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="26.490000000000002%" id="mcps1.2.5.1.4"><p id="p64013131210"><a name="p64013131210"></a><a name="p64013131210"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2401131317111"><td class="cellrowborder" valign="top" width="19.96%" headers="mcps1.2.5.1.1 "><p id="p7456151716289"><a name="p7456151716289"></a><a name="p7456151716289"></a></p>
<p id="p74782179285"><a name="p74782179285"></a><a name="p74782179285"></a>TakeManualBackupService.execute</p>
</td>
<td class="cellrowborder" valign="top" width="29.060000000000002%" headers="mcps1.2.5.1.2 "><pre class="screen" id="screen163871619122619"><a name="screen163871619122619"></a><a name="screen163871619122619"></a><span>{</span>
  <span>sla_id</span><span>: </span><span>string</span><span>;</span><span>// SLA id</span>
  <span>proxy_id</span><span>?: </span><span>string</span><span>;</span><span>// 代理id</span>
  <span>host_ip</span><span>?: </span><span>string</span><span>;</span> <span>// ip</span>
  <span>resource_id</span><span>: </span><span>string</span><span>;</span><span>// 资源id</span>
  <span>resource_type</span><span>: </span><span>string</span><span>;</span> <span>// 资源类型</span>
<span>}</span></pre>
</td>
<td class="cellrowborder" valign="top" width="24.490000000000002%" headers="mcps1.2.5.1.3 "><p id="p240119137113"><a name="p240119137113"></a><a name="p240119137113"></a>src/ProtectManager/component/PM_GUI/</p>
<p id="p52501771319"><a name="p52501771319"></a><a name="p52501771319"></a>src/service/console/src/app/shared/services/take-manual-backup.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="26.490000000000002%" headers="mcps1.2.5.1.4 "><p id="p1140119131316"><a name="p1140119131316"></a><a name="p1140119131316"></a>调用TakeManualBackupComponent组件中的onOK函数，调用接口下发备份任务。</p>
</td>
</tr>
<tr id="row2688627152918"><td class="cellrowborder" valign="top" width="19.96%" headers="mcps1.2.5.1.1 "><p id="p1219192618359"><a name="p1219192618359"></a><a name="p1219192618359"></a>projectedObjectApiService.manualBackupV1ProtectedObjectsResourceIdActionBackupPost</p>
</td>
<td class="cellrowborder" valign="top" width="29.060000000000002%" headers="mcps1.2.5.1.2 "><pre class="screen" id="screen67216182510"><a name="screen67216182510"></a><a name="screen67216182510"></a><span>{</span>
  <span>/**</span>
<span>   * </span><span>保护对象资源</span><span>ID</span>
<span>   */</span>
  <span>resourceId</span><span>: </span><span>string</span><span>;</span>
  <span>body</span><span>: </span><span>{</span>
    <span>/**</span>
<span>     * </span><span>备份动作</span>
     <span>*/</span>
    <span>action</span><span>: </span><span>PolicyActionEnum</span><span>;</span>

    <span>/**</span>
<span>     * </span><span>副本名</span>
     <span>*/</span>
    <span>copy_name</span><span>?: </span><span>string</span><span>;</span>

    <span>/**</span>
<span>     * </span><span>绑定</span><span>SLA</span><span>的</span><span>ID</span>
<span>     */</span>
    <span>sla_id</span><span>: </span><span>string</span><span>;</span>
  <span>}</span><span>;</span>
<span>}</span>
<span>type </span>PolicyActionEnum <span>=</span>
  <span>'full' </span><span>|</span>
  <span>'log' </span><span>|</span>
  <span>'cumulative_increment' </span><span>|</span>
  <span>'difference_increment' </span><span>|</span>
  <span>'replication' </span><span>|</span>
  <span>'archiving'</span><span>;</span></pre>
</td>
<td class="cellrowborder" valign="top" width="24.490000000000002%" headers="mcps1.2.5.1.3 "><p id="p13114431555"><a name="p13114431555"></a><a name="p13114431555"></a>src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/projected-object-api.service.ts</p>
</td>
<td class="cellrowborder" valign="top" width="26.490000000000002%" headers="mcps1.2.5.1.4 "><p id="p10688627172913"><a name="p10688627172913"></a><a name="p10688627172913"></a>调用PM接口下发备份任务</p>
</td>
</tr>
</tbody>
</table>

```
{ // 资源备份参数
  "copy_name": "backup_1755159447512",
  "action": "full",
  "sla_id": "e48024b2-0a8b-41b5-9580-516a4844c6db"
}
```

### 2.2.3. 恢复<a name="ZH-CN_TOPIC_0000002408926470"></a>

1.  适配资源详情中的副本列表，修改resource-detail.service.ts，将新增的应用类型加入其中，key是应用的subType，value是需要展示的tab页\(总览、副本数据、任务\)。

    作用是点击资源名称时，会弹出资源详情抽屉，可以查看总览、副本数据以及任务

2.  适配数据利用中的副本列表，在business/explore/copy-data中新建组件copy-demo-fileset。

    ng g m copy-demo-fileset --routing

    ng g c copy-demo-fileset --module=copy-demo-fileset

    html中加入框架代码aui-copy-resource-list，ts中定义resourceType、header和childResourceType

    ```
    <aui-copy-resource-list [resourceType]="resourceType" [header]="header" [childResourceType]="childResourceType">
    </aui-copy-resource-list>
    ```

    ```
    import { Component, OnInit } from '@angular/core';
    import { DataMap, I18NService, ResourceType } from 'app/shared';
    @Component({
      selector: 'aui-copy-demo-fileset',
      templateUrl: './copy-demo-fileset.component.html',
      styleUrls: ['./copy-demo-fileset.component.less']
    })
    export class CopyDemoFilesetComponent implements OnInit{
      header = this.i18n.get('文件集Demo');
      resourceType = ResourceType.DEMO_FILESET;
      childResourceType = [DataMap.Resource_Type.DemoFileset.value];
    
      constructor(private i18n: I18NService) {}
    
      ngOnInit(): void {}
    }
    ```

3.  修改copy-file-service-routing.module.ts，增加路由

    ```
    {
      path: 'demo-fileset',
      loadChildren: () =>
        import('../copy-demo-fileset/copy-demo-fileset.module').then(mod => mod.CopyDemoFilesetModule),
      canActivateChild: [RedirectGuard]
    },
    ```

    然后切换到文件集Demo，可以看到已经生效了

    ![](figures/zh-cn_image_0000002408926534.png)

4.  创建恢复组件demo-fileset-restore.component，然后将这个组件和模块引入到restore.service.ts的restore函数中。

    ng g m demo-fileset-restore

    ng g c demo-fileset-restore --module=demo-fileset-restore

    ```
    case DataMap.Resource_Type.DemoFileset.value:
      assign(modalExtParams, {
        lvContent: DemoFilesetRestoreComponent,
        lvWidth: MODAL_COMMON.normalWidth + 100
      });
      break;
    ```

    此时点击恢复就能看到组件已经生效

    ![](figures/zh-cn_image_0000002408766686.png)

5.  restore组件中需要实现restore函数，调用RestoreV2Service.CreateRestoreTask下发恢复任务

    ```
    restore(): Observable<void> {
      return new Observable<void>((observer: Observer<void>) => {
        const params = this.getParams(); // 构造恢复参数
        this.restoreV2Service
          .CreateRestoreTask({ CreateRestoreTaskRequestBody: params as any })
          .subscribe(
            res => {
              observer.next();
              observer.complete();
            },
            err => {
              observer.error(err);
              observer.complete();
            }
          );
      });
    }
    ```

    **表 1** **恢复接口介绍**

    <a name="table1965316454143"></a>
    <table><thead align="left"><tr id="row1665316457145"><th class="cellrowborder" valign="top" width="19.96%" id="mcps1.2.5.1.1"><p id="p4653114511411"><a name="p4653114511411"></a><a name="p4653114511411"></a>接口名称</p>
    </th>
    <th class="cellrowborder" valign="top" width="29.060000000000002%" id="mcps1.2.5.1.2"><p id="p46531845201412"><a name="p46531845201412"></a><a name="p46531845201412"></a>参数</p>
    </th>
    <th class="cellrowborder" valign="top" width="24.490000000000002%" id="mcps1.2.5.1.3"><p id="p13653645201414"><a name="p13653645201414"></a><a name="p13653645201414"></a>接口所在文件</p>
    </th>
    <th class="cellrowborder" valign="top" width="26.490000000000002%" id="mcps1.2.5.1.4"><p id="p1465374513147"><a name="p1465374513147"></a><a name="p1465374513147"></a>接口作用说明</p>
    </th>
    </tr>
    </thead>
    <tbody><tr id="row66531945141418"><td class="cellrowborder" valign="top" width="19.96%" headers="mcps1.2.5.1.1 "><p id="p6653114581414"><a name="p6653114581414"></a><a name="p6653114581414"></a></p>
    <p id="p1465334516144"><a name="p1465334516144"></a><a name="p1465334516144"></a>RestoreV2Service.CreateRestoreTask</p>
    </td>
    <td class="cellrowborder" valign="top" width="29.060000000000002%" headers="mcps1.2.5.1.2 "><pre class="screen" id="screen19468155914210"><a name="screen19468155914210"></a><a name="screen19468155914210"></a><span>{</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复时保护代理的</span><span>ID</span><span>列表</span>
       <span>*/</span>
      <span>agents</span><span>?: </span>Array<span>&lt;</span><span>string</span><span>&gt;</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>副本</span><span>ID</span>
    <span>   */</span>
      <span>copyId</span><span>: </span><span>string</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复参数，以</span><span>key/value</span><span>键值对存放</span>
       <span>*/</span>
      <span>extendInfo</span><span>?: </span><span>{}</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复时对某些要恢复的对象进行过滤，比如：</span>
       <span>* </span><span>比如根据一定的过滤规则只恢复某些类型文件或目录</span>
       <span>*/</span>
      <span>filters</span><span>?: </span>Array<span>&lt;</span>Filter<span>&gt;</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复方式</span>
       <span>* CR</span><span>：普通恢复</span>
       <span>* IR</span><span>：即时恢复</span>
       <span>* FLR</span><span>：细粒度恢复（文件级恢复）</span>
       <span>*/</span>
      <span>restoreType</span><span>: </span><span>'CR' </span><span>| </span><span>'IR' </span><span>| </span><span>'FLR'</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复任务脚本配置，需要</span><span>agent</span><span>框架来执行的脚本，应该设置到此参数中</span>
       <span>*/</span>
      <span>scripts</span><span>?: </span>TaskScript<span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复子对象列表，细粒度恢复时指定要具体恢复的子对象，如</span>
       <span>* </span><span>恢复子对象列表，细粒度恢复时指定要具体恢复的子对象，如：</span>
       <span>* 1</span><span>、文件系统恢复时可以指定只恢复哪些目录</span>
       <span>* 2</span><span>、虚拟机恢复时指定恢复哪些磁盘</span>
       <span>* 3</span><span>、数据库实例恢复时指定恢复实例下的某个数据库</span>
       <span>*/</span>
      <span>subObjects</span><span>?: </span>Array<span>&lt;</span><span>string</span><span>&gt;</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复的目标环境的</span><span>ID</span>
    <span>   */</span>
      <span>targetEnv</span><span>: </span><span>string</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复的目标位置，</span><span>original - </span><span>原位置，</span><span>new - </span><span>新位置</span><span>, native-</span><span>恢复到</span><span>A8000</span><span>本机</span>
       <span>*/</span>
      <span>targetLocation</span><span>: </span><span>'original' </span><span>| </span><span>'new' </span><span>| </span><span>'native'</span><span>;</span>
    
      <span>/**</span>
    <span>   * </span><span>恢复的目标对象</span><span>ID</span><span>，如：</span>
       <span>* 1</span><span>、虚拟机恢复时可以目标主机或集群的</span><span>ID</span><span>，或虚拟机</span><span>ID</span>
    <span>   * 2</span><span>、文件系统恢复时，为目标的目录地址</span>
       <span>* 3</span><span>、数据库恢复时为目标实例</span><span>ID</span>
    <span>   */</span>
      <span>targetObject</span><span>: </span><span>string</span><span>;</span>
    <span>}</span></pre>
    </td>
    <td class="cellrowborder" valign="top" width="24.490000000000002%" headers="mcps1.2.5.1.3 "><p id="p196531645171415"><a name="p196531645171415"></a><a name="p196531645171415"></a>src/ProtectManager/component/PM_GUI/</p>
    <p id="p4653164515146"><a name="p4653164515146"></a><a name="p4653164515146"></a>src/service/console/src/app/shared/services/take-manual-backup.service.ts</p>
    </td>
    <td class="cellrowborder" valign="top" width="26.490000000000002%" headers="mcps1.2.5.1.4 "><p id="p16653104591415"><a name="p16653104591415"></a><a name="p16653104591415"></a>调用TakeManualBackupComponent组件中的onOK函数，调用接口下发备份任务。</p>
    </td>
    </tr>
    </tbody>
    </table>

    ```
    {
      "copyId": "71e29fd6-6939-465a-b930-dd1510fd7c72",
      "targetEnv": "7acaa836-ab68-4e62-a0bf-e5d77940dc4c",
      "restoreType": "normalRestore",
      "targetLocation": "new",
      "filters": [],
      "agents": [],
      "extendInfo": {
        "restoreOption": "OVERWRITING",
        "channels": 1,
        "is_OS_restore": false,
        "reboot_system_after_restore": false
      },
      "scripts": {
        "preScript": "",
        "postScript": "",
        "failPostScript": ""
      },
      "targetObject": "C:\\$Recycle.Bin"
    }
    ```

## 2.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002442445749"></a>

vscdoe需要安装angular插件

webstorm 开箱即用不用额外做配置

1.  将二进制包解压后，将node\_modules文件夹拷贝到src/ProtectManager/component/PM\_GUI/src/service/console/package.json同层下
2.  然后修改angular.json中的baseHref，修改为

    "baseHref": "/console/",

3.  控制台中执行npm run gen 根据yaml文件生成对应的接口service，每次开源版本发布更新后，都要重新执行一次该命令。
4.  再执行 npm start 启动项目

**常见问题**

-   如启动时遇到报错 out of memory

    原因是nodejs分配到的内存太小了，可以适当调大内存。修改package.json中的启动命令可以暂时规避这个问题。

    \{ "start": "node --max-old-space-size=8192 ./node\_modules/@angular/cli/bin/ng serve --proxy-config proxy.conf.json --port 1000" \}

-   npm run gen 报错找不到ng-swagger-gen

    原因是手动导入的node\_modules可能识别模块有问题，手动修改一下package.json中的gen命令。

    \{ "gen": "npm run pre-swagger && npm run pre-gen && npx ./node\_modules/ng-swagger-gen -c codegen.json" \}

-   npm start 启动项目报错too many open files ...

    GUI里面有大量的联机帮助文档，启动项目时被系统限制了打开文件数量，可以使用ulimit -n 2048调大句柄或者移除assets/help文件夹。

## 2.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002408926494"></a>

```
npm run open-build 执行打包
执行编译时之前修改的angular.json需要还原
```

# 3. 控制面开发指南（蔡润峰）<a name="ZH-CN_TOPIC_0000002442445745"></a>





## 3.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002408766634"></a>

java 部分

![](figures/zh-cn_image_0000002442325997.png)

```
pm-common: 公共的API、工具类、常量 
pm-framework:  通用框架，影响多个特性。备份恢复需要实现的接口在pm-access-provider-sdk里。 
pm-main-server: 启动模块 
pm-plugin: 插件模块 新增插件写在这里
```

Python部分

![](figures/zh-cn_image_0000002408766806.png)

## 3.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002408766630"></a>

3.2.1 资源注册

注册接口实现

```
@Override
public void register(ProtectedEnvironment environment) {
    // 校验同一受保护环境是否被重复注册
    checkEnvironmentRepeat(environment);
    // 查询已注册的 Nutanix 资源数量是否已经达到上限
    checkNutanixCount(environment);
    // 校验参数格式，并填充需要从其他模块获取的参数
    checkAndPrepareParam(environment);
    // 获取 agent 环境信息列表
    List<ProtectedEnvironment> agentEnvList = getAgentEnvironment(environment);
    // 检查连通性
    checkConnectivity(environment, agentEnvList);
    // Nutanix 特性需要从 agent 中查询版本信息并回填到 environment 中
    updateEnvironment(environment, agentEnvList);
    // 更新环境状态
    updateStatus(environment);
}
```

扫描接口实现

```
@Override
public List<ProtectedResource> scan(ProtectedEnvironment environment) {
    log.info("Scan environment start, environment id: {}", environment.getUuid());
    ResourceScanParam resourceScanParam = new ResourceScanParam();
    resourceScanParam.setEnvironment(environment);
    return scanByAgent(this::scanResourceByAgent, resourceScanParam);
}

private List<ProtectedResource> scanResourceByAgent(ResourceScanParam resourceScanParam) {
    Endpoint endpoint = resourceScanParam.getEndpoint();
    ProtectedEnvironment environment = resourceScanParam.getEnvironment();
    log.info("Start to scan Nutanix environment, agentId:{}, envId:{}", endpoint.getId(), environment.getUuid());
    // 扫描 Nutanix Cluster 资源
    List<ProtectedResource> nutanixClusterResources = doScanResources(endpoint, Lists.newArrayList(),
            ResourceSubTypeEnum.NUTANIX_CLUSTER, environment);
    // 扫描 Nutanix Host 资源
    List<ProtectedResource> nutanixHostResources = doScanResources(endpoint, Lists.newArrayList(),
            ResourceSubTypeEnum.NUTANIX_HOST, environment);
    // 扫描 Nutanix VM 资源
    List<ProtectedResource> nutanixVmResources = doScanResources(endpoint, Lists.newArrayList(),
            ResourceSubTypeEnum.NUTANIX_VM, environment);
    List<ProtectedResource> resources = Lists.newArrayList();
    resources.addAll(nutanixClusterResources);
    resources.addAll(nutanixHostResources);
    resources.addAll(nutanixVmResources);
    resources = fillResourcePath(Lists.newArrayList(resources), environment);
    resources = updateVmCountInClusterAndHost(resources);
    log.info("Finished scanning Nutanix environment, agentId:{}, envId:{}",
            endpoint.getId(), environment.getUuid());
    return resources;
}
```

**图 1**  资源接入场景树<a name="fig173834951516"></a>  
![](figures/资源接入场景树.png "资源接入场景树")

3.2.1.1资源

资源分为主要ProtectedResource和ProtectedEnvironment两个类。

ProtectedResource：一般的资源概念，为主要的操作对象，例如：主机，数据库，虚拟机，FC等

ProtectedEnvironment：特定化的资源概念，为顶层资源，表示一类资源的顶点。经常表示为环境的概念，表示一个资源所属的环境。

1.  **资源注册和修改**

    重点是实现EnvironmentProvider接口和ResourceProvider接口

    资源子类添加在ResourceSubTypeEnum

    1.  环境

        实现EnvironmentProvider接口，其中register为注册前检查

        src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-framework/pm-access-provider-sdk/src/main/java/openbackup/data/protection/access/provider/sdk/resource/EnvironmentProvider.java

    2.  资源

        实现ResourceProvider接口，其中，check为注册前检查, updateCheck为更新前检查

        src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-framework/pm-access-provider-sdk/src/main/java/openbackup/data/protection/access/provider/sdk/resource/ResourceProvider.java

    3.  定义subType枚举

        位置：

        -   java src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-common/src/main/java/openbackup/system/base/sdk/resource/model/ResourceSubTypeEnum.java
        -   python resource\_enum.py src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/common/enums/resource\_enum.py

    4.  配置json文件

        src/main/resources/plugins

2.  **资源删除**

    ResourceProvider接口的preHandleDelete可以做删除前处理

**表 1**  资源注册

<a name="table8400141319110"></a>
<table><thead align="left"><tr id="row84017139110"><th class="cellrowborder" valign="top" width="19.99%" id="mcps1.2.5.1.1"><p id="p3401213617"><a name="p3401213617"></a><a name="p3401213617"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="29.03%" id="mcps1.2.5.1.2"><p id="p184011613812"><a name="p184011613812"></a><a name="p184011613812"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="24.51%" id="mcps1.2.5.1.3"><p id="p040171313115"><a name="p040171313115"></a><a name="p040171313115"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="26.47%" id="mcps1.2.5.1.4"><p id="p64013131210"><a name="p64013131210"></a><a name="p64013131210"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2401131317111"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.2.5.1.1 "><p id="p114011513912"><a name="p114011513912"></a><a name="p114011513912"></a>register</p>
</td>
<td class="cellrowborder" valign="top" width="29.03%" headers="mcps1.2.5.1.2 "><p id="p1635435322318"><a name="p1635435322318"></a><a name="p1635435322318"></a>ProtectedEnvironment env：待注册的环境，包括用户名、密码、环境名称、端口等环境参数。</p>
<p id="p9354125322310"><a name="p9354125322310"></a><a name="p9354125322310"></a>openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment</p>
</td>
<td class="cellrowborder" valign="top" width="24.51%" headers="mcps1.2.5.1.3 "><p id="p240119137113"><a name="p240119137113"></a><a name="p240119137113"></a>openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#register</p>
</td>
<td class="cellrowborder" valign="top" width="26.47%" headers="mcps1.2.5.1.4 "><p id="p1140119131316"><a name="p1140119131316"></a><a name="p1140119131316"></a>环境注册接口，插件实现该接口，验证环境是否可联通、登录</p>
</td>
</tr>
<tr id="row5808141714016"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.2.5.1.1 "><p id="p480811717401"><a name="p480811717401"></a><a name="p480811717401"></a><span>scan</span></p>
</td>
<td class="cellrowborder" valign="top" width="29.03%" headers="mcps1.2.5.1.2 "><p id="p09406464496"><a name="p09406464496"></a><a name="p09406464496"></a><span>输入参数</span>：</p>
<p id="p1994014674918"><a name="p1994014674918"></a><a name="p1994014674918"></a>ProtectedEnvironment env：待资源扫描的环境，包括用户名、密码、环境名称、端口等环境参数。对于数据库来说，环境就是数据库主机，对于VMware虚拟机来说，环境是是ESXi server或vecntet。环境是特殊的资源</p>
<p id="p094014467491"><a name="p094014467491"></a><a name="p094014467491"></a>openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment</p>
<p id="p13940134613497"><a name="p13940134613497"></a><a name="p13940134613497"></a><span>输出参数</span>：</p>
<p id="p15940114612493"><a name="p15940114612493"></a><a name="p15940114612493"></a>List&lt;ProtectedResource&gt;：本环境中与该应用相关的所有资源列表，插件实现可以返回继承ProtectedResource的子类</p>
<p id="p794016464493"><a name="p794016464493"></a><a name="p794016464493"></a>openbackup.data.protection.access.provider.sdk.resource.ProtectedResource</p>
</td>
<td class="cellrowborder" valign="top" width="24.51%" headers="mcps1.2.5.1.3 "><p id="p1280815175405"><a name="p1280815175405"></a><a name="p1280815175405"></a>openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#validate</p>
</td>
<td class="cellrowborder" valign="top" width="26.47%" headers="mcps1.2.5.1.4 "><p id="p10808171714402"><a name="p10808171714402"></a><a name="p10808171714402"></a><span>资源扫描接口，插件实现该接口，上报本环境中的资源列表</span></p>
</td>
</tr>
<tr id="row101121837155113"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.2.5.1.1 "><p id="p1511218373514"><a name="p1511218373514"></a><a name="p1511218373514"></a>validate</p>
</td>
<td class="cellrowborder" valign="top" width="29.03%" headers="mcps1.2.5.1.2 "><p id="p12571826173414"><a name="p12571826173414"></a><a name="p12571826173414"></a>ProtectedEnvironment env：待验证的环境，包括用户名、密码、环境名称、端口等环境参数。</p>
<p id="p1657122663417"><a name="p1657122663417"></a><a name="p1657122663417"></a>openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment</p>
</td>
<td class="cellrowborder" valign="top" width="24.51%" headers="mcps1.2.5.1.3 "><p id="p18112173755114"><a name="p18112173755114"></a><a name="p18112173755114"></a>openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#validate</p>
</td>
<td class="cellrowborder" valign="top" width="26.47%" headers="mcps1.2.5.1.4 "><p id="p7112123712516"><a name="p7112123712516"></a><a name="p7112123712516"></a>环境验证接口，插件实现该接口，验证环境的连通性和输入的环境参数是否合法，用于healthcheck</p>
</td>
</tr>
<tr id="row371494719343"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.2.5.1.1 "><p id="p371484743411"><a name="p371484743411"></a><a name="p371484743411"></a><span>remove</span></p>
</td>
<td class="cellrowborder" valign="top" width="29.03%" headers="mcps1.2.5.1.2 "><p id="p14158103813359"><a name="p14158103813359"></a><a name="p14158103813359"></a>ProtectedResource resource：待删除的资源</p>
<p id="p11582384351"><a name="p11582384351"></a><a name="p11582384351"></a>openbackup.data.protection.access.provider.sdk.resource.ProtectedResource</p>
</td>
<td class="cellrowborder" valign="top" width="24.51%" headers="mcps1.2.5.1.3 "><p id="p471404743420"><a name="p471404743420"></a><a name="p471404743420"></a><span>openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#remove</span></p>
</td>
<td class="cellrowborder" valign="top" width="26.47%" headers="mcps1.2.5.1.4 "><p id="p771414716345"><a name="p771414716345"></a><a name="p771414716345"></a><span>资源删除接口，插件可选实现该接口，处理资源在数据库删除时相关的特殊逻辑</span></p>
</td>
</tr>
</tbody>
</table>

```
// OpenStack环境资源信息
{
  "uuid": "<REDACTED>",// 环境id
  "name": "fusion24arm",// 环境名称
  "type": "OpenStack",// 环境类型
  "subType": "OpenStackContainer",// 环境子类型
  "path": "fusion24arm",// 环境位置
  "createdTime": "2025-01-23 08:24:24.505",// 环境创建时间
  "parentName": null,// 父资源名称
  "parentUuid": null,// 父资源id
  "rootUuid": "<REDACTED>",// 环境id
  "sourceType": "register",// 资源的来源
  "version": null,// 环境版本号
  "protectionStatus": 0,// 保护状态
  "extendInfo": {// 环境扩展信息
    "crlName": "",// 吊销列表文件名
    "crlSize": "",// 吊销列表文件大小
    "certName": "",// ca证书文件名
    "enableCert": "0",// 是否开启证书校验的key，value为“0”或“1”
    "service_id": "<SERVICE_ID>",// 响应结果中的keystone service id key，对应唯一的keystone
    "certSize": "",// ca证书文件大小
    "connection_result": "{\"<ESN>\":{\"end_point\":\"<IP_ADDRESS>,<IP_ADDRESS>\",\"link_status\":1,\"cluster_name\":\"BackupStorage\"}}",// 多集群场景下Agent与节点的连通状态
    // <ESN>: esn号
    // end_point: OP环境ip
    // link_status: OP环境连接状态
    // cluster_name: OP集群名称
    "register_service": "false",// 是否注册到云核Openstack key，是否注册service到OpenStack
    "isRegister": "false",// 是否已注册
    "cps_ip": ""// 代理主机ip，云核场景注册key，注册service的代理ip
  },
  "userId": null,// 用户id
  "authorizedUser": null,// 被授权用户
  "endpoint": "https://identity.<DOMAIN>.com:443/identity/v3",// 注册OpenStack环境时填的KeyStone V3地址
  "port": 0,// 端口号
  "resourceGroupName": null,// 资源组名称
  "resourceGroupId": null,// 资源组id
  "auth": {// 认证信息
    "authType": 1,// 认证类型
    "authKey": "<ADMIN_USER>",// 注册OpenStack环境时填的用户名
    "authPwd": null,// 注册OpenStack环境时填的密码
    "extendInfo": null // 认证信息扩展字段
  },
  "protectedObject": null,// 保护对象
  "protectedAgentExtend": null,// agent扩展表信息，一般为agent扩展表：T_HOST_AGENT_INFO中的字段
  "resourceDesesitization": null,// 资源脱敏信息
  "environment": null,// 环境信息
  "labelList": [],// 标签列表
  "dependencies": null,// 依赖信息
  "linkStatus": "1",// 环境连接状态
  "username": null,// 用户名
  "password": null,// 密码
  "location": null,// 位置
  "osType": null,// 操作系统类型
  "osName": null,// 操作系统名称
  "registerType": null,// 注册类型：1，注册安装，2，更新
  "scanInterval": 3600,// 环境后台扫描时间间隔
  "cluster": false,// 环境集群标识
  "inGroup": false // 是否被资源组添加为子资源
}
```

3.2.1.2 保护

1.  **要去自定义保护的高级参数**

    src/app/protection/object/schemas/extends/params

2.  **适配批量保护注意事项：**
    1.  首先明确应用的保护资源的上下层级关系，以Nutanix举例子\(NutanixCluster-\>NutanixHost-\>NutanixVM\)可以看到 NutanixVM 是现在的最小保护资源。
    2.  在app.protection.object.service.batch\_protection\_service.BatchProtectionService.sync\_resource\_add 中注册除最小保护资源外的所有保护资源。以Nutanix举例子\(NutanixCluster, NutanixHost\)
    3.  在覆写app.protection.object.service.protection\_plugin.ProtectionPlugin.do\_convert\_extend\_parameter时
        1.  除最小保护资源外，其他保护资源的extend\_parameter中需要继承上一级资源extend\_parameter中的binding\_policy、overwrite、resource\_filters、disk\_filters字段
        2.  所有资源的extend\_parameter中均需要继承上一级资源extend\_parameter中的agents字段

3.2.2 备份

备份接口实现

```
@Override
public BackupTask initialize(BackupTask task) {
    String taskId = task.getTaskId();
    log.info("Start Nutanix backup, taskId:{}", taskId);
    // 设置备份格式：0-快照格式（原生格式） 1-目录格式（非原生）
    setCopyFormat(task);
    // 填充磁盘卷信息
    fillProtectSubObjects(task);
    // 设置存储仓信息
    setRepositories(task);
    // 设置速率统计方式
    fillSpeedStatisticsType(task);
    log.info("End Nutanix backup, taskId:{}", taskId);
    return task;
}
```

**图 2**  资源备份场景树<a name="fig51011115161520"></a>  
![](figures/资源备份场景树.png "资源备份场景树")

**表 2**  备份

<a name="table71711811369"></a>
<table><thead align="left"><tr id="row1181918123619"><th class="cellrowborder" valign="top" width="19.838016198380164%" id="mcps1.2.5.1.1"><p id="p18184188363"><a name="p18184188363"></a><a name="p18184188363"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="29.117088291170884%" id="mcps1.2.5.1.2"><p id="p201821820360"><a name="p201821820360"></a><a name="p201821820360"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="24.52754724527547%" id="mcps1.2.5.1.3"><p id="p2181218163619"><a name="p2181218163619"></a><a name="p2181218163619"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="26.517348265173478%" id="mcps1.2.5.1.4"><p id="p1261423918365"><a name="p1261423918365"></a><a name="p1261423918365"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row201851815362"><td class="cellrowborder" valign="top" width="19.838016198380164%" headers="mcps1.2.5.1.1 "><p id="p618161817361"><a name="p618161817361"></a><a name="p618161817361"></a>initialize</p>
</td>
<td class="cellrowborder" valign="top" width="29.117088291170884%" headers="mcps1.2.5.1.2 "><p id="p364555373712"><a name="p364555373712"></a><a name="p364555373712"></a><span>输入参数：</span></p>
<p id="p1964514535373"><a name="p1964514535373"></a><a name="p1964514535373"></a>BackupTask task：待执行的备份任务</p>
<p id="p136451653183714"><a name="p136451653183714"></a><a name="p136451653183714"></a>openbackup.data.protection.access.provider.sdk.backup.v2.BackupTask</p>
<p id="p19645115393715"><a name="p19645115393715"></a><a name="p19645115393715"></a><span>输出参数：</span></p>
<p id="p864515393716"><a name="p864515393716"></a><a name="p864515393716"></a>BackupTask task：待执行的备份任务</p>
</td>
<td class="cellrowborder" valign="top" width="24.52754724527547%" headers="mcps1.2.5.1.3 "><p id="p81891893614"><a name="p81891893614"></a><a name="p81891893614"></a>openbackup.data.protection.access.provider.sdk.backup.v2.BackupInterceptorProvider#initialize</p>
</td>
<td class="cellrowborder" valign="top" width="26.517348265173478%" headers="mcps1.2.5.1.4 "><p id="p4454174153818"><a name="p4454174153818"></a><a name="p4454174153818"></a>初始化备份任务接口，插件可选实现该接口，在任务执行之前</p>
<p id="p345484183817"><a name="p345484183817"></a><a name="p345484183817"></a>1. 检查备份参数</p>
<p id="p1945414183815"><a name="p1945414183815"></a><a name="p1945414183815"></a>2. 填充备份需要的必要参数，比如备份客户端、备份节点、sla信息等</p>
</td>
</tr>
<tr id="row1918111811361"><td class="cellrowborder" valign="top" width="19.838016198380164%" headers="mcps1.2.5.1.1 "><p id="p151851818361"><a name="p151851818361"></a><a name="p151851818361"></a><span>finalize</span></p>
</td>
<td class="cellrowborder" valign="top" width="29.117088291170884%" headers="mcps1.2.5.1.2 "><p id="p1840122454014"><a name="p1840122454014"></a><a name="p1840122454014"></a>PostBackupTask task：后处理的备份任务</p>
<p id="p1840924154012"><a name="p1840924154012"></a><a name="p1840924154012"></a>openbackup.data.protection.access.provider.sdk.backup.v2.PostBackupTask</p>
</td>
<td class="cellrowborder" valign="top" width="24.52754724527547%" headers="mcps1.2.5.1.3 "><p id="p121841810368"><a name="p121841810368"></a><a name="p121841810368"></a><span>openbackup.data.protection.access.provider.sdk.backup.v2.BackupInterceptorProvider#finalize</span></p>
</td>
<td class="cellrowborder" valign="top" width="26.517348265173478%" headers="mcps1.2.5.1.4 "><p id="p18614039133619"><a name="p18614039133619"></a><a name="p18614039133619"></a><span>后处理备份任务接口，插件可选实现该接口，在任务成功或失败之后进行一些必要的处理</span></p>
</td>
</tr>
</tbody>
</table>

BackupTask参考

```
// OpenStack云服务器全量备份
{
  "requestId": "<REDACTED>", // 备份任务id
  "taskId": "<REDACTED>", // 备份任务id
  "copyId": "<REDACTED>", // 副本id
  "backupType": "fullBackup", // 备份类型
  "protectObject": { // 保护对象信息
    "uuid": "<REDACTED>", // 保护资源id
    "name": "del-1315906-vm003", // 保护资源名称
    "type": "CloudServer", // 保护资源类型
    "subType": "OpenStackCloudServer", // 保护资源子类型
    "path": "Default/dc_system_dc138/del-1315906-vm003", // 保护资源在OP上的资源路径
    "rootUuid": "<REDACTED>", // 保护资源的环境id
    "extendInfo": { // 保护资源的扩展属性
      "next_backup_type": "", // 下次备份任务类型
      "domainName": "Default", // domain名称
      "flavorId": "<REDACTED>", // flavor id
      "name": "del-1315906-vm003", // 保护资源名称
      "id": "<REDACTED>", // 保护资源id
      "networks": "external_api;", // 网络信息
      "projectId": "<REDACTED>", // 项目id
      "domainId": "default", // domain id
      "vm_ip": "<IP_ADDRESS>", // 云服务器ip
      "status": "active", // 云服务器状态
      "volInfo": "[{\"id\":\"<REDACTED>\",\"name\":\"<VOLUME_NAME>\",\"bootable\":\"true\",\"size\":\"10\",\"shareable\":\"false\",\"architecture\":\"\",\"fullClone\":\"\",\"volumeType\":\"<VOLUME_TYPE>\",\"device\":\"/dev/vda\"},{\"id\":\"<REDACTED>\",\"name\":\"<VOLUME_NAME>\",\"bootable\":\"true\",\"size\":\"10\",\"shareable\":\"false\",\"architecture\":\"\",\"fullClone\":\"\",\"volumeType\":\"<VOLUME_TYPE>\",\"device\":\"/dev/vdb\"]",
      // volInfo: 云主机的磁盘信息映射key
      // id: 磁盘id
      // name: 磁盘名称
      // bootable: 盘类型：true-系统盘 false-数据盘
      // size: 磁盘大小
      // shareable: 是否共享盘
      // architecture: 盘架构：arm/x86_64
      // fullClone: 是否为克隆卷
      // volumeType: 卷类型
      // device: 挂载路径
      "next_backup_change_cause": "" // 下次备份类型引发原因
    },
    "auth": { // 认证信息
      "authType": 0, // 认证类型
      "authKey": "<ADMIN_USER>", // 注册OpenStack环境时填的用户名
      "authPwd": "********", // 注册OpenStack环境时填的密码
      "extendInfo": {} // 认证信息扩展字段
    },
    "parentUuid": "<REDACTED>", // 父资源id
    "parentName": "dc_system_dc138" // 父资源名称
  },
  "protectSubObjects": [], // 保护子对象列表
  "protectEnv": { // 保护环境信息
    "uuid": "<REDACTED>", // 环境id
    "name": "yunhe", // 环境名称
    "type": "OpenStack", // 环境类型
    "subType": "OpenStackContainer", // 环境子类型
    "path": "yunhe", // 环境位置
    "rootUuid": "<REDACTED>", // 环境id
    "extendInfo": { // 环境扩展信息
      "crlName": "", // 吊销列表文件名
      "crlSize": "", // 吊销列表文件大小
      "certName": "", // ca证书文件名
      "enableCert": "0", // 是否开启证书校验的key，value为“0”或“1”
      "service_id": "<SERVICE_ID>", // 响应结果中的keystone service id key，对应唯一的keystone
      "certSize": "", // ca证书文件大小
      "connection_result": "{\"<ESN>\":{\"end_point\":\"<IP_ADDRESS>,<IP_ADDRESS>,<IP_ADDRESS>\",\"link_status\":1,\"cluster_name\":\"BackupStorage\"}}", //  多集群场景下Agent与节点的连通状态
      // <ESN>: esn号
      // end_point: OP环境ip
      // link_status: OP环境连接状态
      // cluster_name: OP集群名称
      "register_service": "false", // 是否注册到云核Openstack key，是否注册service到OpenStack
      "isRegister": "false", // 是否已注册
      "cps_ip": "" // 代理主机ip，云核场景注册key，注册service的代理ip
    },
    "auth": { // 认证信息
      "authType": 1, // 认证类型
      "authKey": "<ADMIN_USER>", // 注册OpenStack环境时填的用户名
      "authPwd": "********", // 注册OpenStack环境时填的密码
      "extendInfo": { // 认证信息扩展字段
        "enableCert": "0" // 是否开启证书校验的key，value为“0”或“1”
      }
    },
    "endpoint": "https://identity.<DOMAIN>.com/identity/v3", // 注册OpenStack环境时填的KeyStone V3地址
    "port": 0, // 端口号
    "linkStatus": "1" // 环境连接状态
  },
  "agents": [ // 代理信息列表
    {
      "id": "<REDACTED>", // 代理主机id
      "ip": "<IP_ADDRESS>", // 代理主机ip
      "port": 59526, // 代理主机端口号
      "advanceParams": {} // 代理主机高级参数
    }
  ],
  "dataLayout": { // 数据布局
    "srcEncryption": false, // 是否开启源端加密
    "dstDeduption": true, // 是否开启目标端去重，默认开启，使用存储底座的去重功能
    "srcDeduption": false, // 是否开启源标端去重
    "dstCompression": true, // 是否开启目标端压缩，默认开启，使用存储底座的压缩功能
    "linkEncryption": false, // 是否开启备份链路加密
    "srcCompression": false, // 是否开启源标端压缩
    "dstEncryption": false, // 是否开启目标端加密
    "clientProtocolType": 0, // 客户端协议类型, 默认使用IP协议，0：IP协议，1：DATA_TURBO协议
    "characterSet": 0 // windows任务使用
  },
  "scripts": {}, // 脚本信息
  "advanceParams": { // 备份高级参数
    "first_backup_esn": "<ESN>", // 首次备份esn
    "priority_backup_target": "<REDACTED>", // 优先备份节点id
    "esn": "<ESN>", // esn信息
    "last_backup_esn": "<ESN>", // 上次备份esn
    "worm_switch": "false", // SLA是否开启worm设置
    "first_backup_target": "<REDACTED>", // 首次备份节点id
    "available_capacity_threshold": "20", // 生产存储剩余容量阈值
    "all_disk": "True", // 备份下发的是否全部磁盘参数key
    "user_info": "{\"userId\":\"<REDACTED>\",\"userName\":\"<USER_NAME>\",\"lock\":false,\"description\":\"<DESCRIPTION>\",\"sessionControl\":true,\"sessionLimit\":8,\"accessControl\":\"\",\"defaultUser\":true,\"rolesSet\":[{\"creatorId\":\"<REDACTED>\",\"roleId\":\"<ROLE_ID>\",\"createTime\":\"<TIMESTAMP>\",\"userNum\":0,\"roleDescription\":\"<ROLE_DESC>\",\"roleName\":\"<ROLE_NAME>\",\"is_default\":false}],\"sysAdmin\":true,\"userType\":\"COMMON\",\"loginType\":0,\"dynamicCodeEmail\":\"\",\"login\":false,\"neverExpire\":false}",
    // user_info: 用户信息
    // userId: 用户id
    // userName: 用户名称
    // lock: 是否被锁定
    // description: 描述信息
    // sessionControl: 是否开启会话限制
    // sessionLimit: session个数控制
    // accessControl: 访问权限级别
    // defaultUser: 是否为默认用户
    // rolesSet: 用户角色信息列表
    // creatorId: 创建者ID
    // roleId: 角色id
    // createTime: 创建时间
    // userNum: 角色关联用户数量
    // roleDescription: 角色描述信息
    // roleName: 角色名称
    // is_default: 是否为默认用户
    // sysAdmin: 是否为系统管理员
    // userType: 用户类型
    // loginType: 登录类型
    // dynamicCodeEmail: 邮件动态口令
    // login: 是否已登录
    // neverExpire: 密码是否永不过期
    "enable_security_archive": "false", // 是否开启安全归档
    "disk_info": "[]", // 磁盘信息
    "next_cause_param": "0", // 下次备份变更的原因key，value为NextBackupChangeCauseEnum.index，如果没有原因，则为0
    "priority_backup_esn": "<ESN>", // 优先备份esn
    "last_backup_target": "<REDACTED>", // 上次备份esn
    "open_consistent_snapshots": "false", // 是否开启备份一致性快照
    "agentMountType": "mount" // agent挂载方式
  },
  "copyFormat": 0, // 副本格式
  "repositories": [ // 存储库信息列表
    {
      "id": "<REDACTED>", // 存储库id
      "type": 1, // 存储库类型，0-META_REPOSITORY，1-DATA_REPOSITORY，2-CACHE_REPOSITORY
      "protocol": 1, // 存储协议，具体定义参考{@see RepositoryProtocolEnum}
      "role": 0, // 当前仓库的角色，0-master，1-slave, 默认配置 0
      "extendInfo": { // 存储库扩展信息
        "esn": "<ESN>", // esn号
        "storage_info": { // 备份存储库信息
          "storage_device": "<REDACTED>", // 备份存储设备
          "storage_pool": "0" // 存储池
        },
        "capacityAvailable": true // 容量阈值 key
      },
      "extendAuth": { // 存储仓库的认证信息
        "authType": 2, // 认证类型
        "authKey": "<ADMIN_USER>", // 认证用户名
        "authPwd": "********" // 认证密码
      },
      "endpoint": { // 存储仓ip信息
        "id": "<REDACTED>", // 存储仓id
        "ip": "<IP_ADDRESS>,<IP_ADDRESS>,<IP_ADDRESS>", // 存储仓ip
        "port": 8088, // 存储仓port
        "advanceParams": {} // 存储仓高级参数
      },
      "local": true, // 是否为本地存储
      "localCluster": true, // 多集群场景，是否为当前任务执行节点的存储
      "isLocal": true, // 是否为本地存储
      "isLocalCluster": true // 多集群场景，是否为当前任务执行节点的存储
    },
    {
      "id": "<REDACTED>", // 存储库id
      "type": 2, // 存储库类型，0-META_REPOSITORY，1-DATA_REPOSITORY，2-CACHE_REPOSITORY
      "protocol": 1, // 存储协议，具体定义参考{@see RepositoryProtocolEnum}
      "role": 0, // 当前仓库的角色，0-master，1-slave, 默认配置 0
      "extendInfo": { // 存储库扩展信息
        "esn": "<ESN>", // esn号
        "storage_info": { // 备份存储库信息
          "storage_device": "<REDACTED>", // 备份存储设备
          "storage_pool": "0" // 存储池
        },
        "capacityAvailable": true // 容量阈值 key
      },
      "extendAuth": { // 存储仓库的认证信息
        "authType": 2, // 认证类型
        "authKey": "<ADMIN_USER>", // 认证用户名
        "authPwd": "********" // 认证密码
      },
      "endpoint": { // 存储仓ip信息
        "id": "<REDACTED>", // 存储仓id
        "ip": "<IP_ADDRESS>,<IP_ADDRESS>,<IP_ADDRESS>", // 存储仓ip
        "port": 8088, // 存储仓port
        "advanceParams": {} //  存储仓高级参数
      },
      "local": true, // 是否为本地存储
      "localCluster": true, // 多集群场景，是否为当前任务执行节点的存储
      "isLocal": true, // 是否为本地存储
      "isLocalCluster": true // 多集群场景，是否为当前任务执行节点的存储
    }
  ]
}
```

3.2.3 恢复

恢复接口实现

```
@Override
public RestoreTask initialize(RestoreTask task) {
    String taskId = task.getTaskId();
    String targetId = task.getTargetObject().getUuid();
    log.info("Start Nutanix restore, taskId:{}, targetId:{}", taskId, targetId);
    // 填充环境扩展信息
    fillEnvironmentExtendInfo(task);
    // 填充恢复卷信息
    fillSubObjects(task);
    // 填充恢复目标扩展信息
    fillTargetExtendInfo(task);
    // 填充恢复模式
    fillRestoreMode(task);
    // 填充恢复目标位置
    fillRestoreTargetLocation(task);
    log.info("End Nutanix restore, taskId:{}, targetId:{}", taskId, targetId);
    return task;
}
```

**图 3**  资源恢复场景树<a name="fig1071233014245"></a>  
![](figures/资源恢复场景树.png "资源恢复场景树")

**表 3**  恢复

<a name="table12567115512504"></a>
<table><thead align="left"><tr id="row5568195512505"><th class="cellrowborder" valign="top" width="19.99%" id="mcps1.2.5.1.1"><p id="p1556819557509"><a name="p1556819557509"></a><a name="p1556819557509"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="29.03%" id="mcps1.2.5.1.2"><p id="p656855595019"><a name="p656855595019"></a><a name="p656855595019"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="24.51%" id="mcps1.2.5.1.3"><p id="p75684554507"><a name="p75684554507"></a><a name="p75684554507"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="26.47%" id="mcps1.2.5.1.4"><p id="p1556835513507"><a name="p1556835513507"></a><a name="p1556835513507"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1056855585018"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.2.5.1.1 "><p id="p1556865516504"><a name="p1556865516504"></a><a name="p1556865516504"></a>initialize</p>
</td>
<td class="cellrowborder" valign="top" width="29.03%" headers="mcps1.2.5.1.2 "><p id="p15365123412618"><a name="p15365123412618"></a><a name="p15365123412618"></a><span>输入参数：</span></p>
<p id="p16365193419618"><a name="p16365193419618"></a><a name="p16365193419618"></a>RestoreTask task：待执行的恢复任务</p>
<p id="p0365173418610"><a name="p0365173418610"></a><a name="p0365173418610"></a>openbackup.data.protection.access.provider.sdk.restore.v2.RestoreTask</p>
<p id="p11365203415613"><a name="p11365203415613"></a><a name="p11365203415613"></a><span>输出参数：</span></p>
<p id="p173658343617"><a name="p173658343617"></a><a name="p173658343617"></a>RestoreTask task：待执行的恢复任务</p>
</td>
<td class="cellrowborder" valign="top" width="24.51%" headers="mcps1.2.5.1.3 "><p id="p14985522065"><a name="p14985522065"></a><a name="p14985522065"></a>openbackup.data.protection.access.provider.sdk.restore.v2.RestoreInterceptorProvider#initialize</p>
</td>
<td class="cellrowborder" valign="top" width="26.47%" headers="mcps1.2.5.1.4 "><p id="p4527254667"><a name="p4527254667"></a><a name="p4527254667"></a>初始化恢复任务接口，插件必选实现该接口，在任务执行之前</p>
<p id="p16527754267"><a name="p16527754267"></a><a name="p16527754267"></a>1. 检查副本恢复的参数，如待恢复节点版本校验</p>
<p id="p1452755412610"><a name="p1452755412610"></a><a name="p1452755412610"></a>2. 填充恢复所需要的必要参数，比如待恢复节点、设置恢复速度</p>
</td>
</tr>
<tr id="row85685555505"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.2.5.1.1 "><p id="p4568155510503"><a name="p4568155510503"></a><a name="p4568155510503"></a><span>finalize</span></p>
</td>
<td class="cellrowborder" valign="top" width="29.03%" headers="mcps1.2.5.1.2 "><p id="p1774973020715"><a name="p1774973020715"></a><a name="p1774973020715"></a><span>输入参数：</span></p>
<p id="p47491301475"><a name="p47491301475"></a><a name="p47491301475"></a>PostRestoreTask task：后处理的恢复任务</p>
<p id="p12749330571"><a name="p12749330571"></a><a name="p12749330571"></a></p>
<p id="p16749203011718"><a name="p16749203011718"></a><a name="p16749203011718"></a><span>输入参数：</span></p>
<p id="p19749113013711"><a name="p19749113013711"></a><a name="p19749113013711"></a>如果有错，抛出异常</p>
</td>
<td class="cellrowborder" valign="top" width="24.51%" headers="mcps1.2.5.1.3 "><p id="p6568115513502"><a name="p6568115513502"></a><a name="p6568115513502"></a>openbackup.data.protection.access.provider.sdk.restore.v2.RestoreInterceptorProvider#<span>finalize</span></p>
</td>
<td class="cellrowborder" valign="top" width="26.47%" headers="mcps1.2.5.1.4 "><p id="p1456814552505"><a name="p1456814552505"></a><a name="p1456814552505"></a><span>后处理恢复任务接口，插件可选实现该接口，在任务成功或失败之后进行一些必要的处理</span></p>
</td>
</tr>
</tbody>
</table>

RestoreTask参考

```
// OpenStack云服务器整机恢复到原位置下发参数信息
{
  "requestId": "<REDACTED>", // 恢复任务id
  "taskId": "<REDACTED>", // 恢复任务id
  "copyId": "<REDACTED>", // 副本id
  "targetEnv": { // 目标环境信息
    "uuid": "<REDACTED>",// 环境id
    "name": "yunhe",// 环境名称
    "type": "OpenStack",// 环境类型
    "subType": "OpenStackContainer",// 环境子类型
    "path": "yunhe",// 环境位置
    "rootUuid": "<REDACTED>",// 环境id
    "extendInfo": {// 环境扩展信息
      "crlName": "",// 吊销列表文件名
      "crlSize": "",// 吊销列表文件大小
      "certName": "",// ca证书文件名
      "enableCert": "0",// 是否开启证书校验的key，value为“0”或“1”
      "service_id": "<SERVICE_ID>",// 响应结果中的keystone service id key，对应唯一的keystone
      "certSize": "",// ca证书文件大小
      "connection_result": "{\"<ESN>\":{\"end_point\":\"<IP_ADDRESS>,<IP_ADDRESS>,<IP_ADDRESS>\",\"link_status\":1,\"cluster_name\":\"BackupStorage\"}}",
      // <ESN>: esn号
      // end_point: OP环境ip
      // link_status: OP环境连接状态
      // cluster_name: OP集群名称
      "register_service": "false",// 是否注册到云核Openstack key，是否注册service到OpenStack
      "projectId": "<REDACTED>",// 项目id
      "isRegister": "false",// 是否已注册
      "cps_ip": ""// 代理主机ip，云核场景注册key，注册service的代理ip
    },
    "auth": {// 认证信息
      "authType": 1,// 认证类型
      "authKey": "<ADMIN_USER>",// 注册OpenStack环境时填的用户名
      "authPwd": "********",// 注册OpenStack环境时填的密码
      "extendInfo": {// 认证信息扩展字段
        "enableCert": "0"// 是否开启证书校验的key，value为“0”或“1”
      }
    },
    "endpoint": "https://identity.<DOMAIN>.com/identity/v3",// 注册OpenStack环境时填的KeyStone V3地址
    "port": 0,// 端口号
    "nodes": [],// 节点列表信息
    "linkStatus": "1"// 环境连接状态
  },
  "targetObject": {// 目标对象信息
    "uuid": "<REDACTED>", // 目标资源id，云服务器id
    "name": "del_0328_01", // 资源名称，云服务器名称
    "type": "CloudServer",// 资源类型
    "subType": "OpenStackCloudServer",// 资源子类型
    "path": "Default/dc_system_dc138/del_0328_01",// 资源位置
    "rootUuid": "",// 环境id
    "extendInfo": {// 资源扩展信息
      "flavor": "{\"id\":\"<REDACTED>\"}", // flavor id
      "powerState": "1", // 上下电状态 key 0:下电 1:上电
      "domainName": "Default", // domain名称
      "availabilityZone": "{\"name\":\"<AVAILABILITY_ZONE>\"}",// 可用区信息
      "domainId": "default",// doamin id
      "network": "[{\"id\":\"<REDACTED>\",\"ip\":\"\"}]",
      // network: 网络信息
      // id: 网络id
      // ip: 网络ip
    },
    "auth": { // 认证信息
      "authType": 0, // 认证类型
      "authKey": "<ADMIN_USER>", // 注册OpenStack环境时填的用户名
      "authPwd": "********", // 注册OpenStack环境时填的密码
      "extendInfo": {} // 认证信息扩展字段
    },
    "parentUuid": "<REDACTED>", // 父资源id
    "parentName": "" // 父资源名称
  },
  "repositories": [ // 存储库信息列表
    {
      "id": "<REDACTED>", // 存储库id
      "type": 1, // 存储库类型，0-META_REPOSITORY，1-DATA_REPOSITORY，2-CACHE_REPOSITORY
      "protocol": 1, // 存储协议，具体定义参考{@see RepositoryProtocolEnum}
      "role": 0, // 当前仓库的角色，0-master，1-slave, 默认配置 0
      "remotePath": [// 存储仓路径
        {
          "type": 0,// 类型：0-元数据，Meta区数据；1-用户数据，Data区数据
          "path": "/CloudServer_<REDACTED>_su0/source_policy_<REDACTED>_Context_Global_MD",// 具体存储路径
          "id": "1424"// 文件系统 ID
        },
        {
          "type": 1,// 类型：0-元数据；1-普通数据
          "path": "/CloudServer_<REDACTED>_su0/source_policy_<REDACTED>_Context",// 具体存储路径
          "id": "1424"// 文件系统 ID
        }
      ],
      "extendInfo": { // 存储库扩展信息
        "esn": "<ESN>", // esn号
        "storage_info": { // 备份存储库信息
          "storage_device": "<REDACTED>", // 备份存储设备
          "storage_pool": "0" // 存储池
        },
        "capacityAvailable": true, // 容量阈值 key
        "copy_format": 0 // 副本格式
      },
      "extendAuth": { // 存储仓库的认证信息
        "authType": 2, // 认证类型
        "authKey": "<ADMIN_USER>", // 认证用户名
        "authPwd": "********" // 认证密码
      },
      "endpoint": { // 存储仓ip信息
        "id": "<REDACTED>", // 存储仓id
        "ip": "<IP_ADDRESS>,<IP_ADDRESS>,<IP_ADDRESS>", // 存储仓ip
        "port": 8088, // 存储仓port
        "advanceParams": {} // 存储仓高级参数
      },
      "local": true, // 是否为本地存储
      "localCluster": true,
      "isLocal": true, // 是否为本地存储
      "isLocalCluster": true
    },
    {
      "id": "<REDACTED>", // 存储库id
      "type": 2, // 存储库类型，0-META_REPOSITORY，1-DATA_REPOSITORY，2-CACHE_REPOSITORY
      "protocol": 1, // 存储协议，具体定义参考{@see RepositoryProtocolEnum}
      "role": 0, // 当前仓库的角色，0-master，1-slave, 默认配置 0
      "remotePath": [// 存储仓路径
        {
          "type": 1,// 类型：0-元数据；1-普通数据
          "path": "/CloudServer_CacheDataRepository_su0/<REDACTED>",// 具体存储路径
          "id": "410"// 文件系统 ID
        }
      ],
      "extendInfo": { // 存储库扩展信息
        "esn": "<ESN>", // esn号
        "storage_info": { // 备份存储库信息
          "storage_device": "<REDACTED>", // 备份存储设备
          "storage_pool": "0" // 存储池
        },
        "capacityAvailable": true // 容量阈值 key
      },
      "extendAuth": { // 存储仓库的认证信息
        "authType": 2, // 认证类型
        "authKey": "<ADMIN_USER>", // 认证用户名
        "authPwd": "********" // 认证密码
      },
      "endpoint": { // 存储仓ip信息
        "id": "<REDACTED>", // 存储仓id
        "ip": "<IP_ADDRESS>,<IP_ADDRESS>,<IP_ADDRESS>", // 存储仓ip
        "port": 8088, // 存储仓port
        "advanceParams": {} // 存储仓高级参数
      },
      "local": true, // 是否为本地存储
      "localCluster": true, // 多集群场景，是否为当前任务执行节点的存储
      "isLocal": true, // 是否为本地存储
      "isLocalCluster": true // 多集群场景，是否为当前任务执行节点的存储
    }
  ],
  "agents": [ // 代理信息列表
    {
      "id": "<REDACTED>", // 代理主机id
      "ip": "<IP_ADDRESS>", // 代理主机ip
      "port": 59526, // 代理主机端口号
      "advanceParams": {} // 代理主机高级参数
    }
  ],
  "dataLayout": { // 数据布局
    "clientProtocolType": 0, // 客户端协议类型, 默认使用IP协议，0：IP协议，1：DATA_TURBO协议
    "characterSet": 0 // windows任务使用
  },
  "restoreType": "normalRestore",// 恢复类型
  "restoreMode": "LocalRestore",// 恢复模式
  "targetLocation": "original", // 恢复目标位置，新位置 or 原位置
  "subObjects": [ // 子对象信息，磁盘信息
    {
      "uuid": "<REDACTED>", // 磁盘id
      "name": "<VOLUME_NAME>", // 磁盘名称
      "extendInfo": { // 磁盘扩展信息
        "targetVolume": "{\"size\":10,\"volumeTypeName\":\"<VOLUME_TYPE>\",\"isNewDisk\":\"true\",\"bootable\":\"true\"}"
        // targetVolume: 目标卷信息
        // size: 目标卷大小
        // volumeTypeName: 目标卷名称
        // isNewDisk: 扫描时的OpenStack的磁盘是否是新建磁盘
        // bootable: 盘类型：true-系统盘 false-数据盘
      }
    },
    {
      "uuid": "<REDACTED>", // 磁盘id
      "name": "<VOLUME_NAME>", // 磁盘名称
      "extendInfo": { // 磁盘扩展信息
        "targetVolume": "{\"size\":10,\"volumeTypeName\":\"<VOLUME_TYPE>\",\"isNewDisk\":\"true\",\"bootable\":\"true\"}"
        // targetVolume: 目标卷信息
        // size: 目标卷大小
        // volumeTypeName: 目标卷名称
        // isNewDisk: 扫描时的OpenStack的磁盘是否是新建磁盘
        // bootable: 盘类型：true-系统盘 false-数据盘
      }
    }
  ],
  "filters": [], // 过滤条件信息
  "advanceParams": { // 恢复任务高级参数
    "restoreLevel": "0", // 恢复级别 key 0:虚拟机恢复 1:卷恢复
    "powerState": "1", // 上下电状态 key 0:下电 1:上电
    "copyVerify": "false",// 是否进行副本校验
    "isDeleteOriginalVM": "false", // 是否删除原云服务器
    "user_info": "{\"userId\":\"<REDACTED>\",\"userName\":\"<USER_NAME>\",\"lock\":false,\"description\":\"<DESCRIPTION>\",\"sessionControl\":true,\"sessionLimit\":8,\"accessControl\":\"\",\"defaultUser\":true,\"rolesSet\":[{\"creatorId\":\"<REDACTED>\",\"roleId\":\"<ROLE_ID>\",\"createTime\":\"<TIMESTAMP>\",\"userNum\":0,\"roleDescription\":\"<ROLE_DESC>\",\"roleName\":\"<ROLE_NAME>\",\"is_default\":false}],\"sysAdmin\":true,\"userType\":\"COMMON\",\"loginType\":0,\"dynamicCodeEmail\":\"\",\"login\":false,\"neverExpire\":false}",
    // user_info: 用户信息
    // userId: 用户id
    // userName: 用户名称
    // lock: 是否被锁定
    // description: 描述信息
    // sessionControl: 是否开启会话限制
    // sessionLimit: session个数控制
    // accessControl: 访问权限级别
    // defaultUser: 是否为默认用户
    // rolesSet: 用户角色信息列表
    // creatorId: 创建者ID
    // roleId: 角色id
    // createTime: 创建时间
    // userNum: 角色关联用户数量
    // roleDescription: 角色描述信息
    // roleName: 角色名称
    // is_default: 是否为默认用户
    // sysAdmin: 是否为系统管理员
    // userType: 用户类型
    // loginType: 登录类型
    // dynamicCodeEmail: 邮件动态口令
    // login: 是否已登录
    // neverExpire: 密码是否永不过期
    "agentMountType": "mount" // agent挂载方式
  }
}
```

## 3.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002442325793"></a>

idea

pycharm

**在IDEA或PyCharm中git代码遇到超长文件名的问题**

```
git config --global core.longpaths true
```

## 3.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002442325833"></a>

本地maven仓配置

打开maven settings文件，添加如下localRepository和mirror配置，路径替换为本地maven仓路径，将open-eBackup-bin/ProtectManager/PM\_MAVEN.tar.gz 解压到本地maven仓

![](figures/zh-cn_image_0000002408926550.png)

切到src/ProtectManager/component/PM\_Boot\_Dependencies，执行maven install安装依赖

去到新增应用下执行maven install，最后到pm-main-server下执行maven install 可得pm-main-server.jar

# 4. Agent开发指南（和建凡）<a name="ZH-CN_TOPIC_0000002442325829"></a>

备份客户端插件化框架层包含了Agent模块和基础插件框架模块

Agent模块：客户端信息管理，任务和请求下发等；

基础插件框架：定义了一套插件的通用接口，具体的操作需要由各个插件自行实现；各个插件实现实现了具体的功能；

Agent跟备份服务端通过rest进行通信；

Agent跟基础插件框架通过thrift通信，定义了一套thrift通信的函数；

![](figures/zh-cn_image_0000002408766698.png)





## 4.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002408766610"></a>

4.1.1 Agent代码结构介绍

4.1.1.1 一层目录

![](figures/zh-cn_image_0000002408926530.png)

**表 1**  Agent一层目录介绍

<a name="table53309111401"></a>
<table><thead align="left"><tr id="row1733014113409"><th class="cellrowborder" valign="top" width="17.29%" id="mcps1.2.3.1.1"><p id="p1333019117409"><a name="p1333019117409"></a><a name="p1333019117409"></a>路径</p>
</th>
<th class="cellrowborder" valign="top" width="82.71%" id="mcps1.2.3.1.2"><p id="p15330151114407"><a name="p15330151114407"></a><a name="p15330151114407"></a>说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row233071184010"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.2.3.1.1 "><p id="p233071120405"><a name="p233071120405"></a><a name="p233071120405"></a>bin</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.2.3.1.2 "><p id="p1330161110407"><a name="p1330161110407"></a><a name="p1330161110407"></a>存放一些脚本，主要用于客户端安装、升级等客户端操作，以及备份过程中依赖的脚本。</p>
</td>
</tr>
<tr id="row1633091194018"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.2.3.1.1 "><p id="p12330181117408"><a name="p12330181117408"></a><a name="p12330181117408"></a>build</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.2.3.1.2 "><p id="p6330311184010"><a name="p6330311184010"></a><a name="p6330311184010"></a>存放构建客户端Agent包的脚本，主要是Agent在linux编译打包、windows下编译打包、aix下编译打包等。</p>
</td>
</tr>
<tr id="row1051363774118"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.2.3.1.1 "><p id="p14513437184113"><a name="p14513437184113"></a><a name="p14513437184113"></a>ci</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.2.3.1.2 "><p id="p1951319373419"><a name="p1951319373419"></a><a name="p1951319373419"></a>自动化构建工程入口脚本，下层调用build目录内的脚本来编译出Agent包；以及最终生成备份客户端软件包</p>
</td>
</tr>
<tr id="row16191452417"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.2.3.1.1 "><p id="p1719184534110"><a name="p1719184534110"></a><a name="p1719184534110"></a>conf</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.2.3.1.2 "><p id="p11194455416"><a name="p11194455416"></a><a name="p11194455416"></a>存放一些Agent的配置文件</p>
</td>
</tr>
<tr id="row155261117114214"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.2.3.1.1 "><p id="p4526121744219"><a name="p4526121744219"></a><a name="p4526121744219"></a>open_src</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.2.3.1.2 "><p id="p17526181714213"><a name="p17526181714213"></a><a name="p17526181714213"></a>存放依赖的其他开源三方</p>
</td>
</tr>
<tr id="row01926248422"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.2.3.1.1 "><p id="p7193162454212"><a name="p7193162454212"></a><a name="p7193162454212"></a>src</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.2.3.1.2 "><p id="p91931424174213"><a name="p91931424174213"></a><a name="p91931424174213"></a>C++源码</p>
</td>
</tr>
<tr id="row3143419436"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.2.3.1.1 "><p id="p0116349431"><a name="p0116349431"></a><a name="p0116349431"></a>vsprj</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.2.3.1.2 "><p id="p131234154318"><a name="p131234154318"></a><a name="p131234154318"></a>windows工程文件</p>
</td>
</tr>
</tbody>
</table>

Agent源码目录介绍

![](figures/zh-cn_image_0000002408766682.png)

Agent C++源码路径介绍

<a name="table1616181839"></a>
<table><thead align="left"><tr id="row1011218136"><th class="cellrowborder" valign="top" width="17.29%" id="mcps1.1.3.1.1"><p id="p1915181339"><a name="p1915181339"></a><a name="p1915181339"></a>路径</p>
</th>
<th class="cellrowborder" valign="top" width="82.71%" id="mcps1.1.3.1.2"><p id="p1021018739"><a name="p1021018739"></a><a name="p1021018739"></a>说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row13216189311"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p1411832954"><a name="p1411832954"></a><a name="p1411832954"></a>agent</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p124072417518"><a name="p124072417518"></a><a name="p124072417518"></a>主函数以及模块入口</p>
</td>
</tr>
<tr id="row528188320"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p911716214514"><a name="p911716214514"></a><a name="p911716214514"></a>alarm</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p164062041455"><a name="p164062041455"></a><a name="p164062041455"></a>发送告警的能力</p>
</td>
</tr>
<tr id="row727181233"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p711718211516"><a name="p711718211516"></a><a name="p711718211516"></a>common</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p140654451"><a name="p140654451"></a><a name="p140654451"></a>公共使用的一些变量和函数</p>
</td>
</tr>
<tr id="row7221816311"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p711615219510"><a name="p711615219510"></a><a name="p711615219510"></a>host</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p144060415512"><a name="p144060415512"></a><a name="p144060415512"></a>客户端在线信息展示</p>
</td>
</tr>
<tr id="row2271818314"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p16116721655"><a name="p16116721655"></a><a name="p16116721655"></a>message</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p19406124152"><a name="p19406124152"></a><a name="p19406124152"></a>rest，dpp等消息通信框架</p>
</td>
</tr>
<tr id="row821418239"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p611612216516"><a name="p611612216516"></a><a name="p611612216516"></a>pluginfx</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p968815468134"><a name="p968815468134"></a><a name="p968815468134"></a>插件管理，包括插件拉起，插件通信，插件资源配置等</p>
</td>
</tr>
<tr id="row18217181136"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p111510211513"><a name="p111510211513"></a><a name="p111510211513"></a>plugins</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p6393241559"><a name="p6393241559"></a><a name="p6393241559"></a>Agent提供的服务组件，客户端修改，备份任务处理的入口</p>
</td>
</tr>
<tr id="row272935661512"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p1672913560153"><a name="p1672913560153"></a><a name="p1672913560153"></a>rootexec</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p13729115614150"><a name="p13729115614150"></a><a name="p13729115614150"></a>Agent提权执行的一些能力</p>
</td>
</tr>
<tr id="row1040401165"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p6408051619"><a name="p6408051619"></a><a name="p6408051619"></a>servicecenter</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p14341426131810"><a name="p14341426131810"></a><a name="p14341426131810"></a>提供挂载能力，为插件提供存储仓库</p>
</td>
</tr>
<tr id="row181030481618"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p81031541165"><a name="p81031541165"></a><a name="p81031541165"></a>taskmanager</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p15103144171612"><a name="p15103144171612"></a><a name="p15103144171612"></a>任务管理模块，Agent任务定义，生成与管理</p>
</td>
</tr>
<tr id="row13650121661610"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p1065031615165"><a name="p1065031615165"></a><a name="p1065031615165"></a>tools</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p18650916151616"><a name="p18650916151616"></a><a name="p18650916151616"></a>提供一些工具，如进程监控工具monitor，提供一些内部处理的工具agentcli等</p>
</td>
</tr>
</tbody>
</table>

4.1.2  基础插件框架介绍

Agent跟插件通信是通过thrift消息来进行的，定义了一套thrift通信接口；详情请关注src/framework/thrift\_files路径下的thrift文件

**表 2**  Agent与插件的thrift服务

<a name="table748574842616"></a>
<table><thead align="left"><tr id="row34852048202619"><th class="cellrowborder" valign="top" width="15.67%" id="mcps1.2.6.1.1"><p id="p174851248202610"><a name="p174851248202610"></a><a name="p174851248202610"></a>服务</p>
</th>
<th class="cellrowborder" valign="top" width="17.990000000000002%" id="mcps1.2.6.1.2"><p id="p20485154882613"><a name="p20485154882613"></a><a name="p20485154882613"></a>定义文件</p>
</th>
<th class="cellrowborder" valign="top" width="12.1%" id="mcps1.2.6.1.3"><p id="p748518483266"><a name="p748518483266"></a><a name="p748518483266"></a>调用者</p>
</th>
<th class="cellrowborder" valign="top" width="11.08%" id="mcps1.2.6.1.4"><p id="p5486348192616"><a name="p5486348192616"></a><a name="p5486348192616"></a>执行者</p>
</th>
<th class="cellrowborder" valign="top" width="43.16%" id="mcps1.2.6.1.5"><p id="p184861248172616"><a name="p184861248172616"></a><a name="p184861248172616"></a>说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row778494343714"><td class="cellrowborder" valign="top" width="15.67%" headers="mcps1.2.6.1.1 "><p id="p0784643133720"><a name="p0784643133720"></a><a name="p0784643133720"></a>RegisterPluginService</p>
</td>
<td class="cellrowborder" rowspan="3" valign="top" width="17.990000000000002%" headers="mcps1.2.6.1.2 "><p id="p497592183819"><a name="p497592183819"></a><a name="p497592183819"></a>ApplicationProtectFramework.thrift</p>
</td>
<td class="cellrowborder" valign="top" width="12.1%" headers="mcps1.2.6.1.3 "><p id="p15293720153814"><a name="p15293720153814"></a><a name="p15293720153814"></a>插件</p>
</td>
<td class="cellrowborder" valign="top" width="11.08%" headers="mcps1.2.6.1.4 "><p id="p510618259388"><a name="p510618259388"></a><a name="p510618259388"></a>Agent</p>
</td>
<td class="cellrowborder" valign="top" width="43.16%" headers="mcps1.2.6.1.5 "><p id="p15785343193711"><a name="p15785343193711"></a><a name="p15785343193711"></a>注册插件：插件启动时，上报自己的进程和监听端口信息给Agent，Agent将对插件插件进行管控</p>
</td>
</tr>
<tr id="row215119254323"><td class="cellrowborder" valign="top" headers="mcps1.2.6.1.1 "><p id="p215152517329"><a name="p215152517329"></a><a name="p215152517329"></a>ShareResource</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.2 "><p id="p6293020123814"><a name="p6293020123814"></a><a name="p6293020123814"></a>插件</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.3 "><p id="p610611250385"><a name="p610611250385"></a><a name="p610611250385"></a>Agent</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.4 "><p id="p16151202514321"><a name="p16151202514321"></a><a name="p16151202514321"></a>共享资源管理：支持插件在服务端创建一个共享资源以及加锁访问，不同客户端间协调控制</p>
</td>
</tr>
<tr id="row6939422103214"><td class="cellrowborder" valign="top" headers="mcps1.2.6.1.1 "><p id="p1939112215323"><a name="p1939112215323"></a><a name="p1939112215323"></a>JobService</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.2 "><p id="p029317204387"><a name="p029317204387"></a><a name="p029317204387"></a>插件</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.3 "><p id="p2106152553815"><a name="p2106152553815"></a><a name="p2106152553815"></a>Agent</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.4 "><p id="p99400229321"><a name="p99400229321"></a><a name="p99400229321"></a>任务服务：提供添加任务，上报任务详情，上报副本，查询副本等相关接口</p>
</td>
</tr>
<tr id="row154861848112620"><td class="cellrowborder" valign="top" width="15.67%" headers="mcps1.2.6.1.1 "><p id="p11486114832611"><a name="p11486114832611"></a><a name="p11486114832611"></a>PluginService</p>
</td>
<td class="cellrowborder" rowspan="3" valign="top" width="17.990000000000002%" headers="mcps1.2.6.1.2 "><p id="p19486124822611"><a name="p19486124822611"></a><a name="p19486124822611"></a>ApplicationProtectPlugin.thrift</p>
</td>
<td class="cellrowborder" valign="top" width="12.1%" headers="mcps1.2.6.1.3 "><p id="p9486114818260"><a name="p9486114818260"></a><a name="p9486114818260"></a>Agent</p>
</td>
<td class="cellrowborder" valign="top" width="11.08%" headers="mcps1.2.6.1.4 "><p id="p648654812620"><a name="p648654812620"></a><a name="p648654812620"></a>插件</p>
</td>
<td class="cellrowborder" valign="top" width="43.16%" headers="mcps1.2.6.1.5 "><p id="p17486154842620"><a name="p17486154842620"></a><a name="p17486154842620"></a>插件管理：查询插件，判断插件是否正常服务</p>
</td>
</tr>
<tr id="row12486248142615"><td class="cellrowborder" valign="top" headers="mcps1.2.6.1.1 "><p id="p1848614842613"><a name="p1848614842613"></a><a name="p1848614842613"></a>ApplicationService</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.2 "><p id="p748619481262"><a name="p748619481262"></a><a name="p748619481262"></a>Agent</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.3 "><p id="p34861848142617"><a name="p34861848142617"></a><a name="p34861848142617"></a>插件</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.4 "><p id="p18486154802611"><a name="p18486154802611"></a><a name="p18486154802611"></a>资源注册：发现资源，连接资源，查询资源详情等接口</p>
</td>
</tr>
<tr id="row12641928162714"><td class="cellrowborder" valign="top" headers="mcps1.2.6.1.1 "><p id="p064132872716"><a name="p064132872716"></a><a name="p064132872716"></a>ProtectService</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.2 "><p id="p1864192820278"><a name="p1864192820278"></a><a name="p1864192820278"></a>Agent</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.3 "><p id="p264102822713"><a name="p264102822713"></a><a name="p264102822713"></a>插件</p>
</td>
<td class="cellrowborder" valign="top" headers="mcps1.2.6.1.4 "><p id="p5646288271"><a name="p5646288271"></a><a name="p5646288271"></a>任务服务</p>
</td>
</tr>
</tbody>
</table>

从上面的表格中可以看出来，插件需要实现PluginService，ApplicationService，ProtectService的功能；Agent会调用这些接口来下发注册、备份任务等。

同时Agent也提供了一些接口供插件调用；

下面我们将基于当前的几个插件的实现来做介绍。

4.1.2.1 资源注册

基础插件框架资源注册调用类图

![](figures/zh-cn_image_0000002442445785.png)

对于ApplicationService和ProtectService中部分接口，基础插件框架通过dlsym函数从新增插件so中调用对应的具体实现。

文件集的FilePlugin.h和FilePlugin.cpp里对下面的接口进行了定义和实现，代码路径：src/AppPlugins/file/src/job/FilePlugin.cpp

4.1.2.2 任务相关

基础插件框架任务类图

![](figures/zh-cn_image_0000002408766662.png)

对于ProtectService中任务相关接口，基础插件框架定义了任务工厂基类JobFactoryBase和任务基类BasicJob；

各插件需实现自己的工厂和任务，基础插件框架将会通过工厂创建出任务，然后创建一个线程来执行任务，并将任务放到任务管理器来进行管理。

4.1.2.3 基础插件框架源码介绍

![](figures/zh-cn_image_0000002408926526.png)

Agent C++源码路径介绍

<a name="table13254457141310"></a>
<table><thead align="left"><tr id="row132541571135"><th class="cellrowborder" valign="top" width="17.29%" id="mcps1.1.3.1.1"><p id="p132541957181311"><a name="p132541957181311"></a><a name="p132541957181311"></a>路径</p>
</th>
<th class="cellrowborder" valign="top" width="82.71%" id="mcps1.1.3.1.2"><p id="p17254257191315"><a name="p17254257191315"></a><a name="p17254257191315"></a>说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row172547573131"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p185559337367"><a name="p185559337367"></a><a name="p185559337367"></a>client</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p5555193318367"><a name="p5555193318367"></a><a name="p5555193318367"></a>插件作为客户端访问的Agent提供的接口：RegisterPluginService，JobService，ShareResource，SecurityService，FrameworkService</p>
</td>
</tr>
<tr id="row1725495711130"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p1955513337363"><a name="p1955513337363"></a><a name="p1955513337363"></a>job</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p155523383615"><a name="p155523383615"></a><a name="p155523383615"></a>任务基类</p>
</td>
</tr>
<tr id="row10254155771315"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p15551233103613"><a name="p15551233103613"></a><a name="p15551233103613"></a>job_mgr</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p6555193333614"><a name="p6555193333614"></a><a name="p6555193333614"></a>任务管理器</p>
</td>
</tr>
<tr id="row112540576138"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p85541733173612"><a name="p85541733173612"></a><a name="p85541733173612"></a>lib_mgr</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p45541133103619"><a name="p45541133103619"></a><a name="p45541133103619"></a>动态库加载器</p>
</td>
</tr>
<tr id="row52544579139"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p1554633193612"><a name="p1554633193612"></a><a name="p1554633193612"></a>rpc</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p19554103343618"><a name="p19554103343618"></a><a name="p19554103343618"></a>thrift框架</p>
</td>
</tr>
<tr id="row1425419572137"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p5553143363615"><a name="p5553143363615"></a><a name="p5553143363615"></a>server</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p1755320338363"><a name="p1755320338363"></a><a name="p1755320338363"></a>插件实现的服务（提供给Agent调用）：PluginService，ApplicationService，ProtectService</p>
</td>
</tr>
<tr id="row12541857151315"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p8553233193618"><a name="p8553233193618"></a><a name="p8553233193618"></a>startup</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p35531733193611"><a name="p35531733193611"></a><a name="p35531733193611"></a>插件主函数任务，生成可执行二进制文件</p>
</td>
</tr>
<tr id="row142541857101317"><td class="cellrowborder" valign="top" width="17.29%" headers="mcps1.1.3.1.1 "><p id="p20552733183618"><a name="p20552733183618"></a><a name="p20552733183618"></a>utils</p>
</td>
<td class="cellrowborder" valign="top" width="82.71%" headers="mcps1.1.3.1.2 "><p id="p1555293383619"><a name="p1555293383619"></a><a name="p1555293383619"></a>定义了一些常用的函数</p>
</td>
</tr>
</tbody>
</table>

4.1.2.4 Agent与插件包结构介绍

备份客户端最终会被解压安装为一个DataBackup目录，/opt是默认的安装路径（安装路径可以指定）；

![](figures/zh-cn_image_0000002442325869.png)

ProtectClient路径下存放了客户端操作的入口脚本，可对备份客户端进行升级卸载以及进程启动和停止等操作

ProtectClient-E路径下是Agent的安装目录；

Plugins下面是插件的安装目录，包含有插件的安装、启动、停止、卸载脚本，Agent将会调用这些脚本；

Agent启动后，会读取各插件属性信息文件plugin\_attribute\_1.0.0.json；当有某个应用的消息从备份服务端过来时，Agent将会通过应用找到对应的插件，若插件未注册，则通过start脚本将插件拉起

![](figures/zh-cn_image_0000002408926522.png)

4.1.2.5 基础插件框架main函数简要介绍

详情见文件src/framework/src/PluginMain.cpp

通过start脚本启动插件

/opt/DataBackup/ProtectClient/Plugins/FilePlugin/start.sh /opt/DataBackup/ProtectClient/ProtectClient-E/slog/Plugins/FilePlugin 59610 59640 127.0.0.1 59595

传入参数共有五个

参数1：插件的日志存放的路径

参数2：插件服务监听的起始端口

参数3：插件服务监听的结束端口，插件服务里的进程监听的端口将在指定的范围内选取：默认范围【59610，59640】

参数4：Agent的监听ip，agent跟插件部署在同一个主机上，因此ip是127.0.0.1

参数5：Agent thrift服务监听的的端口，插件启动后需要向Agent发起注册

文件集插件的start脚本中，执行插件进程需要传入这5个参数

![](figures/zh-cn_image_0000002442325849.png)

可执行二进制文件中，对这几个参数进行解析

![](figures/zh-cn_image_0000002442325865.png)

函数InitApp中会调用具体插件实现的AppInit函数，参考FilePlugin.h和FilePlugin.cpp文件中AppInit的实现

![](figures/zh-cn_image_0000002442325873.png)

启动任务管理器

![](figures/zh-cn_image_0000002442325861.png)

启动thrift服务：找到一个可用的端口进行监听，并向Agent发起注册；

![](figures/zh-cn_image_0000002442445797.png)

4.1.2.6 新增一个插件包

插件包打入客户端包

在pack\_final\_agent.sh文件的PreparePlugins函数中，将插件包放到了客户端包路径下

![](figures/zh-cn_image_0000002442325857.png)

插件包下载

在src/ProtectAgent/component/protectagent/protectagent/Agent/ci/PackingRules路径下，定义了下载对应操作系统包需要执行的操作

若选定linux下安装文件集插件，下载包的逻辑是找到linux目录，执行FilePlugin.conf的操作，再执行客户端下载的公共操作

![](figures/zh-cn_image_0000002408926518.png)

在FilePlugin.conf里提供拷贝文件集插件的操作

![](figures/zh-cn_image_0000002408766666.png)

在common.conf里提供了打客户端下载包的通用操作

![](figures/zh-cn_image_0000002408766670.png)

4.1.2.7 总结：

当需要新增一个插件时，需要

（1）定义实现资源注册的接口，实现部分任务接口等，参考4.2.2.1；

（2）定义实现一个任务工厂和备份恢复等任务，以及前置、分解、执行、后置等函数接口，参考4.2.2.2；

（3）实现安装、卸载、启动、停止等脚本，做好插件配置文件plugin\_attribute\_1.0.0.json，准备好插件目录和so，参考4.2.2.4；

（4）实现主函数处理逻辑依赖的AppInit函数，打出so包，参考4.2.2.5；

（5）打插件包，并添加插件包到客户端包，以及定义下载插件包的指令，参考4.2.2.6；

文件集定义和实现的接口示例

![](figures/zh-cn_image_0000002442445793.png)

## 4.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002408926466"></a>

4.2.1 资源注册

对于资源注册场景，Agent作为一个中转站，接收服务端发送过来的的rest消息，转换为thrift消息后发送给插件；

下面是资源注册接口对照表

<a name="table17613203915273"></a>
<table><tbody><tr id="row166411239122718"><td class="cellrowborder" valign="top" width="20.89%"><p id="p12642539112718"><a name="p12642539112718"></a><a name="p12642539112718"></a><strong id="b664210393278"><a name="b664210393278"></a><a name="b664210393278"></a>rest接口</strong></p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p788325232811"><a name="p788325232811"></a><a name="p788325232811"></a><strong id="b6695181415294"><a name="b6695181415294"></a><a name="b6695181415294"></a>Agent处理函数</strong></p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p1164273952712"><a name="p1164273952712"></a><a name="p1164273952712"></a><strong id="b1864220397275"><a name="b1864220397275"></a><a name="b1864220397275"></a>thrift接口</strong></p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p1264293972710"><a name="p1264293972710"></a><a name="p1264293972710"></a><strong id="b1964223916275"><a name="b1964223916275"></a><a name="b1964223916275"></a>作用</strong></p>
</td>
</tr>
<tr id="row1764263942715"><td class="cellrowborder" valign="top" width="20.89%"><p id="p144481252152516"><a name="p144481252152516"></a><a name="p144481252152516"></a>/v1/Agent/{<span>appType</span>}/resource</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p148461666813"><a name="p148461666813"></a><a name="p148461666813"></a>AppProtectPlugin::PluginResourceV1</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p196427397276"><a name="p196427397276"></a><a name="p196427397276"></a>ApplicationServiceImp::DiscoverApplications</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p16642143918274"><a name="p16642143918274"></a><a name="p16642143918274"></a>发现应用资源</p>
</td>
</tr>
<tr id="row116421439162715"><td class="cellrowborder" valign="top" width="20.89%"><p id="p7642239162710"><a name="p7642239162710"></a><a name="p7642239162710"></a>/v1/Agent/{<span>appType</span>}/check</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p175619551693"><a name="p175619551693"></a><a name="p175619551693"></a>AppProtectPlugin::PluginCheckV1</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p66421139182711"><a name="p66421139182711"></a><a name="p66421139182711"></a>ApplicationServiceImp::CheckApplication</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p16642139152719"><a name="p16642139152719"></a><a name="p16642139152719"></a>检查资源是否能够连通</p>
</td>
</tr>
<tr id="row126423396272"><td class="cellrowborder" valign="top" width="20.89%"><p id="p86421395276"><a name="p86421395276"></a><a name="p86421395276"></a>/v1/Agent/{<span>appType</span>}/detail</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p1893112713101"><a name="p1893112713101"></a><a name="p1893112713101"></a>AppProtectPlugin::PluginDetailV1</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p1964220396271"><a name="p1964220396271"></a><a name="p1964220396271"></a>ApplicationServiceImp::ListApplicationResource</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p66421639182712"><a name="p66421639182712"></a><a name="p66421639182712"></a>根据列举条件列举资源</p>
</td>
</tr>
<tr id="row5642939102715"><td class="cellrowborder" valign="top" width="20.89%"><p id="p1764215394279"><a name="p1764215394279"></a><a name="p1764215394279"></a>/v2/Agent/{<span>appType</span>}/detail</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p17640619181118"><a name="p17640619181118"></a><a name="p17640619181118"></a>AppProtectPlugin::PluginDetailV2</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p5642539112711"><a name="p5642539112711"></a><a name="p5642539112711"></a>ApplicationServiceImp::ListApplicationResourceV2</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p1064213911278"><a name="p1064213911278"></a><a name="p1064213911278"></a>根据列举条件列举资源，按页返回</p>
</td>
</tr>
<tr id="row8124457141617"><td class="cellrowborder" valign="top" width="20.89%"><p id="p4787104411110"><a name="p4787104411110"></a><a name="p4787104411110"></a>/v2/Agent/{<span>appType</span>}/asyncdetail</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p9621203361114"><a name="p9621203361114"></a><a name="p9621203361114"></a>AppProtectPlugin::PluginAsynDetailV2</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p6799116131718"><a name="p6799116131718"></a><a name="p6799116131718"></a>ApplicationServiceImp::AsyncListApplicationResource</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p1312515791617"><a name="p1312515791617"></a><a name="p1312515791617"></a>异步列举资源</p>
</td>
</tr>
<tr id="row66421439172716"><td class="cellrowborder" valign="top" width="20.89%"><p id="p164243922720"><a name="p164243922720"></a><a name="p164243922720"></a>/v1/Agent/{<span>appType</span>}/cluster</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p4895442141513"><a name="p4895442141513"></a><a name="p4895442141513"></a>AppProtectPlugin::PluginClusterV1</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p26421395278"><a name="p26421395278"></a><a name="p26421395278"></a>ApplicationServiceImp::DiscoverAppCluster</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p1964233952718"><a name="p1964233952718"></a><a name="p1964233952718"></a>查询应用集群列表</p>
</td>
</tr>
<tr id="row96421839162718"><td class="cellrowborder" valign="top" width="20.89%"><p id="p1664273962714"><a name="p1664273962714"></a><a name="p1664273962714"></a>/v1/Agent/{<span>appType</span>}/config</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p29871546156"><a name="p29871546156"></a><a name="p29871546156"></a>AppProtectPlugin::PluginConfigV1</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p564273952715"><a name="p564273952715"></a><a name="p564273952715"></a>ApplicationServiceImp::ListApplicationConfig</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p06422391277"><a name="p06422391277"></a><a name="p06422391277"></a>列举插件配置</p>
</td>
</tr>
<tr id="row19376141815204"><td class="cellrowborder" valign="top" width="20.89%"><p id="p67351196140"><a name="p67351196140"></a><a name="p67351196140"></a>/v1/Agent/{<span>appType</span>}/remove-protect</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p679754181617"><a name="p679754181617"></a><a name="p679754181617"></a>AppProtectPlugin::RemoveProtect</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p162331352162119"><a name="p162331352162119"></a><a name="p162331352162119"></a>ApplicationServiceImp::RemoveProtect</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p1023515217212"><a name="p1023515217212"></a><a name="p1023515217212"></a>移除保护</p>
</td>
</tr>
<tr id="row5247102102014"><td class="cellrowborder" valign="top" width="20.89%"><p id="p16727330181419"><a name="p16727330181419"></a><a name="p16727330181419"></a>/v1/Agent/{<span>appType</span>}/finalizeclear</p>
</td>
<td class="cellrowborder" valign="top" width="23.95%"><p id="p1517261191616"><a name="p1517261191616"></a><a name="p1517261191616"></a>AppProtectPlugin::FinalizeClear</p>
</td>
<td class="cellrowborder" valign="top" width="31.16%"><p id="p6247122119200"><a name="p6247122119200"></a><a name="p6247122119200"></a>ApplicationServiceImp::FinalizeClear</p>
</td>
<td class="cellrowborder" valign="top" width="24%"><p id="p15910332710"><a name="p15910332710"></a><a name="p15910332710"></a>备份副本完成做清理</p>
</td>
</tr>
</tbody>
</table>

当新增一个插件的应用时，需要

（1）在备份服务端侧定义应用类型，实现参考章节3.2.1.1；服务端调用rest接口，将处理指令发送给Agent

（2）在备份客户端插件侧实现如何来处理资源，参考5.3.2.1；Agent收到服务端请求后，将处理指令发送给插件

4.2.2 插件管理

插件管理函数表

<a name="table236255919307"></a>
<table><tbody><tr id="row15362959153016"><td class="cellrowborder" valign="top" width="22.400000000000002%"><p id="p173622593307"><a name="p173622593307"></a><a name="p173622593307"></a><strong id="b2385174264111"><a name="b2385174264111"></a><a name="b2385174264111"></a>thrift接口</strong></p>
</td>
<td class="cellrowborder" valign="top" width="15.190000000000001%"><p id="p1466621995014"><a name="p1466621995014"></a><a name="p1466621995014"></a>参数</p>
</td>
<td class="cellrowborder" valign="top" width="9.2%"><p id="p55521359124312"><a name="p55521359124312"></a><a name="p55521359124312"></a><strong id="b2386194284113"><a name="b2386194284113"></a><a name="b2386194284113"></a>实现者</strong></p>
</td>
<td class="cellrowborder" valign="top" width="53.21%"><p id="p8362185943010"><a name="p8362185943010"></a><a name="p8362185943010"></a><strong id="b9386174213417"><a name="b9386174213417"></a><a name="b9386174213417"></a>作用</strong></p>
</td>
</tr>
<tr id="row436235915300"><td class="cellrowborder" valign="top" width="22.400000000000002%"><p id="p14108132181017"><a name="p14108132181017"></a><a name="p14108132181017"></a>RegisterPluginService::RegisterPlugin</p>
</td>
<td class="cellrowborder" valign="top" width="15.190000000000001%"><p id="p9666121995012"><a name="p9666121995012"></a><a name="p9666121995012"></a>ApplicationPlugin plugin</p>
</td>
<td class="cellrowborder" rowspan="2" valign="top" width="9.2%"><p id="p0482131612449"><a name="p0482131612449"></a><a name="p0482131612449"></a>Agent</p>
</td>
<td class="cellrowborder" valign="top" width="53.21%"><p id="p11363185963013"><a name="p11363185963013"></a><a name="p11363185963013"></a>插件向Agent发起注册，Agent收到后会把插件记录在内存map里，并读取该插件的配置信息</p>
</td>
</tr>
<tr id="row536325913015"><td class="cellrowborder" valign="top"><p id="p1736314596302"><a name="p1736314596302"></a><a name="p1736314596302"></a>RegisterPluginService::UnRegisterPlugin</p>
</td>
<td class="cellrowborder" valign="top"><p id="p176661819145014"><a name="p176661819145014"></a><a name="p176661819145014"></a>ApplicationPlugin plugin</p>
</td>
<td class="cellrowborder" valign="top"><p id="p3363145973019"><a name="p3363145973019"></a><a name="p3363145973019"></a>插件向Agent发起取消注册,</p>
</td>
</tr>
<tr id="row1730205518338"><td class="cellrowborder" valign="top" width="22.400000000000002%"><p id="p11497183415912"><a name="p11497183415912"></a><a name="p11497183415912"></a>PluginServiceImp::QueryPlugin</p>
</td>
<td class="cellrowborder" valign="top" width="15.190000000000001%"><p id="p176661319125020"><a name="p176661319125020"></a><a name="p176661319125020"></a>-</p>
</td>
<td class="cellrowborder" valign="top" width="9.2%"><p id="p195521159144319"><a name="p195521159144319"></a><a name="p195521159144319"></a>插件</p>
</td>
<td class="cellrowborder" valign="top" width="53.21%"><p id="p83019555330"><a name="p83019555330"></a><a name="p83019555330"></a>Agent向插件发起心跳查询，每1min一次，若Agent连续3此查询插件均失败，则会重新拉起插件</p>
</td>
</tr>
</tbody>
</table>

基础插件框架主函数内已经实现和调用了这些接口，新增插件时遵循基础插件框架即可；

返回值ActionResult说明：

```
struct ActionResult
{
    /** execute result
        0   - success               : plugin or proxy framework executes successfully
        100 - continue              : plugin or proxy framework executes successfully, client need to perform this operation continue
        101 - busy                  : plugin or proxy framework is busy, client should perform this operation after a period of time
        200 - internal error        : an internal error occurred in the plugin or proxy framework
     */
    1:required i32 code,
    /** business error code, this error code is need to applied in OMRP */
    2:optional i64 bodyErr,
    /** return result message, message maybe contain failed result */
    3:optional string message
    /** business error parameter */
    4:optional list<string> bodyErrParams
}
```

参数ApplicationPlugin用到的是插件启动后的信息，如监听的ip和端口，进程id

```
struct ApplicationPlugin {
    /** plugin name */
    1:required string name,
    /** plugin rpc service ip address */
    2:required string endPoint,
    /** plugin rpc service ip port */
    3:required i32 port,
    /** plugin running main process */
    4:required string processId
}
```

4.2.3  Agent任务调用接口介绍

任务处理接口表，插件监听下面的函数，并提供实现的动作，Agent调用下列函数将任务传递给插件

<a name="table1616573532919"></a>
<table><tbody><tr id="row141812035192914"><td class="cellrowborder" valign="top" width="7.670000000000002%"><p id="p12500188143513"><a name="p12500188143513"></a><a name="p12500188143513"></a><strong id="b118422036114117"><a name="b118422036114117"></a><a name="b118422036114117"></a>功能</strong></p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p10181183502913"><a name="p10181183502913"></a><a name="p10181183502913"></a><strong id="b8181163511290"><a name="b8181163511290"></a><a name="b8181163511290"></a>thrift函数接口</strong></p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p5324153914507"><a name="p5324153914507"></a><a name="p5324153914507"></a>参数</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p10181183515293"><a name="p10181183515293"></a><a name="p10181183515293"></a><strong id="b1818123519290"><a name="b1818123519290"></a><a name="b1818123519290"></a>作用</strong></p>
</td>
</tr>
<tr id="row71811335172919"><td class="cellrowborder" rowspan="7" valign="top" width="7.670000000000002%"><p id="p1855613618363"><a name="p1855613618363"></a><a name="p1855613618363"></a>备份&middot;</p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p71811535182916"><a name="p71811535182916"></a><a name="p71811535182916"></a>ProtectServiceImp::AllowBackupInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p1324103985018"><a name="p1324103985018"></a><a name="p1324103985018"></a>BackupJob job,</p>
<p id="p1269402915120"><a name="p1269402915120"></a><a name="p1269402915120"></a>BackupLimit limit</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p9181143512915"><a name="p9181143512915"></a><a name="p9181143512915"></a>判断备份主任务是否能在本节点执行</p>
</td>
</tr>
<tr id="row7181935152914"><td class="cellrowborder" valign="top"><p id="p4181173572919"><a name="p4181173572919"></a><a name="p4181173572919"></a>ProtectServiceImp::AllowBackupSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top"><p id="p932416395502"><a name="p932416395502"></a><a name="p932416395502"></a>BackupJob job,</p>
<p id="p13521614175220"><a name="p13521614175220"></a><a name="p13521614175220"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p1918112355295"><a name="p1918112355295"></a><a name="p1918112355295"></a>判断备份子任务是否能在本节点执行</p>
</td>
</tr>
<tr id="row17181143510296"><td class="cellrowborder" valign="top"><p id="p4181203562912"><a name="p4181203562912"></a><a name="p4181203562912"></a>ProtectServiceImp::CheckBackupJobType</p>
</td>
<td class="cellrowborder" valign="top"><p id="p8324183965013"><a name="p8324183965013"></a><a name="p8324183965013"></a>BackupJob job</p>
</td>
<td class="cellrowborder" valign="top"><p id="p6181535112915"><a name="p6181535112915"></a><a name="p6181535112915"></a>检查备份类型（全量或增量）</p>
</td>
</tr>
<tr id="row1518123517293"><td class="cellrowborder" valign="top"><p id="p10181123532912"><a name="p10181123532912"></a><a name="p10181123532912"></a>ProtectServiceImp::AsyncBackupPrerequisite</p>
</td>
<td class="cellrowborder" valign="top"><p id="p2324193912507"><a name="p2324193912507"></a><a name="p2324193912507"></a>BackupJob job</p>
</td>
<td class="cellrowborder" valign="top"><p id="p141811535162912"><a name="p141811535162912"></a><a name="p141811535162912"></a>备份前置任务执行</p>
</td>
</tr>
<tr id="row19181143592911"><td class="cellrowborder" valign="top"><p id="p16181173562912"><a name="p16181173562912"></a><a name="p16181173562912"></a>ProtectServiceImp::AsyncBackupGenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p2324113985019"><a name="p2324113985019"></a><a name="p2324113985019"></a>BackupJob job,</p>
<p id="p1824710845313"><a name="p1824710845313"></a><a name="p1824710845313"></a>i32 nodeNum</p>
</td>
<td class="cellrowborder" valign="top"><p id="p121814357291"><a name="p121814357291"></a><a name="p121814357291"></a>备份分解任务执行</p>
</td>
</tr>
<tr id="row191811535182910"><td class="cellrowborder" valign="top"><p id="p161811635182913"><a name="p161811635182913"></a><a name="p161811635182913"></a>ProtectServiceImp::AsyncExecuteBackupSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p63249391500"><a name="p63249391500"></a><a name="p63249391500"></a>BackupJob job,</p>
<p id="p18131194325310"><a name="p18131194325310"></a><a name="p18131194325310"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p8181183519291"><a name="p8181183519291"></a><a name="p8181183519291"></a>备份业务任务执行</p>
</td>
</tr>
<tr id="row11181735182918"><td class="cellrowborder" valign="top"><p id="p1518123532912"><a name="p1518123532912"></a><a name="p1518123532912"></a>ProtectServiceImp::AsyncBackupPostJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p132443935018"><a name="p132443935018"></a><a name="p132443935018"></a>BackupJob job,</p>
<p id="p8504578548"><a name="p8504578548"></a><a name="p8504578548"></a>SubJob subJob,</p>
<p id="p16434201511543"><a name="p16434201511543"></a><a name="p16434201511543"></a>JobResult backupJobResult</p>
</td>
<td class="cellrowborder" valign="top"><p id="p1818193515294"><a name="p1818193515294"></a><a name="p1818193515294"></a>备份后置任务执行</p>
</td>
</tr>
<tr id="row144655819283"><td class="cellrowborder" rowspan="6" valign="top" width="7.670000000000002%"><p id="p162907362382"><a name="p162907362382"></a><a name="p162907362382"></a>恢复</p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p518133502914"><a name="p518133502914"></a><a name="p518133502914"></a>ProtectServiceImp::AllowRestoreInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p832415394502"><a name="p832415394502"></a><a name="p832415394502"></a>RestoreJob job</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p418111358297"><a name="p418111358297"></a><a name="p418111358297"></a>判断恢复主任务是否能在本节点执行</p>
</td>
</tr>
<tr id="row1254014521286"><td class="cellrowborder" valign="top"><p id="p4181103513290"><a name="p4181103513290"></a><a name="p4181103513290"></a>ProtectServiceImp::AllowRestoreSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top"><p id="p232493915504"><a name="p232493915504"></a><a name="p232493915504"></a>RestoreJob job,</p>
<p id="p105433447543"><a name="p105433447543"></a><a name="p105433447543"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p7181143522910"><a name="p7181143522910"></a><a name="p7181143522910"></a>判断恢复子任务是否能在本节点执行</p>
</td>
</tr>
<tr id="row018153592914"><td class="cellrowborder" valign="top"><p id="p171811635202917"><a name="p171811635202917"></a><a name="p171811635202917"></a>ProtectServiceImp::::AsyncRestorePrerequisite</p>
</td>
<td class="cellrowborder" valign="top"><p id="p83249397503"><a name="p83249397503"></a><a name="p83249397503"></a>RestoreJob job</p>
</td>
<td class="cellrowborder" valign="top"><p id="p51811035152912"><a name="p51811035152912"></a><a name="p51811035152912"></a>恢复前置任务执行</p>
</td>
</tr>
<tr id="row818133514299"><td class="cellrowborder" valign="top"><p id="p20181123510292"><a name="p20181123510292"></a><a name="p20181123510292"></a>ProtectServiceImp::AsyncRestoreGenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p153241239165010"><a name="p153241239165010"></a><a name="p153241239165010"></a>RestoreJob job,</p>
<p id="p1418034217553"><a name="p1418034217553"></a><a name="p1418034217553"></a>i32 nodeNum</p>
</td>
<td class="cellrowborder" valign="top"><p id="p131811335122912"><a name="p131811335122912"></a><a name="p131811335122912"></a>恢复分解任务执行</p>
</td>
</tr>
<tr id="row121816353296"><td class="cellrowborder" valign="top"><p id="p1218133519297"><a name="p1218133519297"></a><a name="p1218133519297"></a>ProtectServiceImp::AsyncExecuteRestoreSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p1232416393506"><a name="p1232416393506"></a><a name="p1232416393506"></a>RestoreJob job,</p>
<p id="p144763416562"><a name="p144763416562"></a><a name="p144763416562"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p19181135122911"><a name="p19181135122911"></a><a name="p19181135122911"></a>恢复业务任务执行</p>
</td>
</tr>
<tr id="row91819357296"><td class="cellrowborder" valign="top"><p id="p6181143516291"><a name="p6181143516291"></a><a name="p6181143516291"></a>ProtectServiceImp::AsyncRestorePostJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p43242394508"><a name="p43242394508"></a><a name="p43242394508"></a>RestoreJob job,</p>
<p id="p20836025175616"><a name="p20836025175616"></a><a name="p20836025175616"></a>SubJob subJob,</p>
<p id="p183771336561"><a name="p183771336561"></a><a name="p183771336561"></a>JobResult restoreJobResult</p>
</td>
<td class="cellrowborder" valign="top"><p id="p1318123519298"><a name="p1318123519298"></a><a name="p1318123519298"></a>恢复后置任务执行</p>
</td>
</tr>
<tr id="row121011211133317"><td class="cellrowborder" rowspan="4" valign="top" width="7.670000000000002%"><p id="p1839711479389"><a name="p1839711479389"></a><a name="p1839711479389"></a>副本删除</p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p973963133314"><a name="p973963133314"></a><a name="p973963133314"></a>ProtectServiceImp::AllowDelCopyInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p10324123915503"><a name="p10324123915503"></a><a name="p10324123915503"></a>DelCopyJob job</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p132614597197"><a name="p132614597197"></a><a name="p132614597197"></a>判断删除任务是否能在本节点执行</p>
</td>
</tr>
<tr id="row5417161316338"><td class="cellrowborder" valign="top"><p id="p8118137193311"><a name="p8118137193311"></a><a name="p8118137193311"></a>ProtectServiceImp::AllowDelCopySubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top"><p id="p173241739205011"><a name="p173241739205011"></a><a name="p173241739205011"></a>DelCopyJob job,</p>
<p id="p2700112055712"><a name="p2700112055712"></a><a name="p2700112055712"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p17417513183317"><a name="p17417513183317"></a><a name="p17417513183317"></a>判断删除任务是否能在本节点执行</p>
</td>
</tr>
<tr id="row126179433337"><td class="cellrowborder" valign="top"><p id="p33284733416"><a name="p33284733416"></a><a name="p33284733416"></a>ProtectServiceImp::AsyncDelCopyGenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p15324439115015"><a name="p15324439115015"></a><a name="p15324439115015"></a>DelCopyJob job,</p>
<p id="p1840414275718"><a name="p1840414275718"></a><a name="p1840414275718"></a>i32 nodeNum</p>
</td>
<td class="cellrowborder" valign="top"><p id="p116171543193313"><a name="p116171543193313"></a><a name="p116171543193313"></a>删除分解任务执行</p>
</td>
</tr>
<tr id="row389164013319"><td class="cellrowborder" valign="top"><p id="p926512136349"><a name="p926512136349"></a><a name="p926512136349"></a>ProtectServiceImp::AsyncDelCopySubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p2324103914504"><a name="p2324103914504"></a><a name="p2324103914504"></a>DelCopyJob job,</p>
<p id="p157291340584"><a name="p157291340584"></a><a name="p157291340584"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p1290154083310"><a name="p1290154083310"></a><a name="p1290154083310"></a>删除业务子任务执行</p>
</td>
</tr>
<tr id="row713416420305"><td class="cellrowborder" rowspan="2" valign="top" width="7.670000000000002%"><p id="p1689413916435"><a name="p1689413916435"></a><a name="p1689413916435"></a>即时挂载</p>
<p id="p25962011195419"><a name="p25962011195419"></a><a name="p25962011195419"></a></p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p18121132123017"><a name="p18121132123017"></a><a name="p18121132123017"></a>ProtectServiceImp::AsyncLivemountGenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p123241839185017"><a name="p123241839185017"></a><a name="p123241839185017"></a>LivemountJob job,</p>
<p id="p276112291589"><a name="p276112291589"></a><a name="p276112291589"></a>i32 nodeNum</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p183071518226"><a name="p183071518226"></a><a name="p183071518226"></a>即时挂载分解任务执行</p>
</td>
</tr>
<tr id="row106231218303"><td class="cellrowborder" valign="top"><p id="p64555255305"><a name="p64555255305"></a><a name="p64555255305"></a>ProtectServiceImp::AsyncExecuteLivemountSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p15324339135020"><a name="p15324339135020"></a><a name="p15324339135020"></a>LivemountJob job,</p>
<p id="p1936215432581"><a name="p1936215432581"></a><a name="p1936215432581"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p2623919308"><a name="p2623919308"></a><a name="p2623919308"></a>即时挂载业务子任务执行</p>
</td>
</tr>
<tr id="row13851858192919"><td class="cellrowborder" rowspan="2" valign="top" width="7.670000000000002%"><p id="p10425141615419"><a name="p10425141615419"></a><a name="p10425141615419"></a>挂载销毁</p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p282953013011"><a name="p282953013011"></a><a name="p282953013011"></a>ProtectServiceImp::AsyncCancelLivemountGenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p2032443905019"><a name="p2032443905019"></a><a name="p2032443905019"></a>CancelLivemountJob job,</p>
<p id="p78401141598"><a name="p78401141598"></a><a name="p78401141598"></a>i32 nodeNum</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p13645711222"><a name="p13645711222"></a><a name="p13645711222"></a>挂载销毁分解任务执行</p>
</td>
</tr>
<tr id="row87721633123011"><td class="cellrowborder" valign="top"><p id="p159901043163014"><a name="p159901043163014"></a><a name="p159901043163014"></a>ProtectServiceImp::AsyncExecuteCancelLivemountSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p18324739125010"><a name="p18324739125010"></a><a name="p18324739125010"></a>CancelLivemountJob job,</p>
<p id="p119101720205917"><a name="p119101720205917"></a><a name="p119101720205917"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p1868579221"><a name="p1868579221"></a><a name="p1868579221"></a>挂载销毁业务子任务执行</p>
</td>
</tr>
<tr id="row1674519366460"><td class="cellrowborder" rowspan="2" valign="top" width="7.670000000000002%"><p id="p1063135219471"><a name="p1063135219471"></a><a name="p1063135219471"></a>索引</p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p2236175734611"><a name="p2236175734611"></a><a name="p2236175734611"></a>ProtectServiceImp::AsyncBuildIndexGenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p1232403935018"><a name="p1232403935018"></a><a name="p1232403935018"></a>BuildIndexJob job,</p>
<p id="p13186040185914"><a name="p13186040185914"></a><a name="p13186040185914"></a>i32 nodeNum</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p537145932218"><a name="p537145932218"></a><a name="p537145932218"></a>索引分解任务执行</p>
</td>
</tr>
<tr id="row840793919465"><td class="cellrowborder" valign="top"><p id="p3775182114716"><a name="p3775182114716"></a><a name="p3775182114716"></a>ProtectServiceImp::AsyncBuildIndexSubJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p832483915507"><a name="p832483915507"></a><a name="p832483915507"></a>BuildIndexJob job,</p>
<p id="p42011754115910"><a name="p42011754115910"></a><a name="p42011754115910"></a>SubJob subJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p15372599228"><a name="p15372599228"></a><a name="p15372599228"></a>索引业务子任务执行</p>
</td>
</tr>
<tr id="row542774802113"><td class="cellrowborder" rowspan="3" valign="top" width="7.670000000000002%"><p id="p084935594716"><a name="p084935594716"></a><a name="p084935594716"></a>公共</p>
</td>
<td class="cellrowborder" valign="top" width="31.110000000000003%"><p id="p6136331249"><a name="p6136331249"></a><a name="p6136331249"></a>ProtectServiceImp::AsyncAbortJob</p>
</td>
<td class="cellrowborder" valign="top" width="22.790000000000003%"><p id="p532403925017"><a name="p532403925017"></a><a name="p532403925017"></a>string jobId,</p>
<p id="p163341840181616"><a name="p163341840181616"></a><a name="p163341840181616"></a>string subJobId,</p>
<p id="p880810476161"><a name="p880810476161"></a><a name="p880810476161"></a>string appType</p>
</td>
<td class="cellrowborder" valign="top" width="38.43%"><p id="p134281648192118"><a name="p134281648192118"></a><a name="p134281648192118"></a>终止任务</p>
</td>
</tr>
<tr id="row122911154162112"><td class="cellrowborder" valign="top"><p id="p42923545219"><a name="p42923545219"></a><a name="p42923545219"></a>ProtectServiceImp::PauseJob</p>
</td>
<td class="cellrowborder" valign="top"><p id="p6289972176"><a name="p6289972176"></a><a name="p6289972176"></a>string jobId,</p>
<p id="p1128915751716"><a name="p1128915751716"></a><a name="p1128915751716"></a>string subJobId,</p>
<p id="p1289679177"><a name="p1289679177"></a><a name="p1289679177"></a>string appType</p>
</td>
<td class="cellrowborder" valign="top"><p id="p13292155422111"><a name="p13292155422111"></a><a name="p13292155422111"></a>停止任务</p>
</td>
</tr>
<tr id="row5528451142618"><td class="cellrowborder" valign="top"><p id="p87851852182614"><a name="p87851852182614"></a><a name="p87851852182614"></a>ProtectServiceImp::QueryJobPermission</p>
</td>
<td class="cellrowborder" valign="top"><p id="p19324183915016"><a name="p19324183915016"></a><a name="p19324183915016"></a>ApplicationEnvironment appEnv,</p>
<p id="p104411335191815"><a name="p104411335191815"></a><a name="p104411335191815"></a>Application application</p>
</td>
<td class="cellrowborder" valign="top"><p id="p35281551112617"><a name="p35281551112617"></a><a name="p35281551112617"></a>获取挂载文件系统后用户，组以及需要设置的文件权限</p>
</td>
</tr>
</tbody>
</table>

上面是常用到的函数；经过插件框架处理后，将被转换为前置、分解、执行、后置四个BasicJob类中的函数；因此插件可以按需实现备份任务、恢复任务、删除任务、索引任务等任务类型；详情参考章节5.1.2，5.2.2以及5.3.2

另外还有一些函数也在使用，此处不再赘述枚举

在基础插件框架创建任务后，这些任务的参数将会被设置到BasicJob的m\_jobCommonInfo里，通过m\_jobCommonInfo-\>GetJobInfo\(\) 函数可以获取到任务的参数；

SubJob参数会被设置到m\_subJobInfo里；

最常用的备份恢复参数介绍：

备份参数BackupJob说明：

```
struct BackupJob {
    /** current requestid in system, using write log for fix issue */
    1:required string requestId,
    /** current main job id */
    2:required string jobId,
    /** backup job parameter*/
    3:required BackupJobParam jobParam,
    /** backup protect environment */
    4:required ApplicationEnvironment protectEnv,
    /** backup protect application */
    5:required Application protectObject,
    /** backup protect application resource*/
    6:optional list<ApplicationResource> protectSubObject,
    /** backup storage respository information, including meta data, data, log, cache */
    7:required list<StorageRepository> repositories,
    /** the copy information to be created */
    8:required Copy copy,
    /** Job extend information, json string format */
    9:optional string extendInfo
}
```

解析获取任务参数示例

![](figures/zh-cn_image_0000002442445809.png)

恢复参数RestoreJob说明：

```
struct RestoreJob {
    /** current requestid in system, using write log for fix issue */
    1:required string requestId,
    /** current main job id */
    2:required string jobId,
    /** restore job parameter */
    3:required RestoreJobParam jobParam,
    /** restore target environment */
    4:required ApplicationEnvironment targetEnv,
    /** restore target application */
    5:required Application targetObject,
    /** restore target application resource, it can be used in fine grained restore */
    6:optional list<ApplicationResource> restoreSubObjects,
    /** copy is used for restoring */
    7:required list<Copy> copies,
    /** Job extend information, json string format */
    8:optional string extendInfo
}
```

解析获取恢复任务参数示例

![](figures/zh-cn_image_0000002408766674.png)

4.2.4  Agent提供的接口

Agent提供了一套thrift接口供插件调用，定义在ApplicationProtectFramework.thrift；

基础插件框架将调用Agent的这些接口封装到了JobService类里，提供静态函数调用；

下面是最常用的几个函数

<a name="table85601547316"></a>
<table><tbody><tr id="row175606413319"><td class="cellrowborder" valign="top" width="24.67%"><p id="p1156013419319"><a name="p1156013419319"></a><a name="p1156013419319"></a><strong id="b7392890162"><a name="b7392890162"></a><a name="b7392890162"></a>thrift接口</strong></p>
</td>
<td class="cellrowborder" valign="top" width="18.12%"><p id="p241195421514"><a name="p241195421514"></a><a name="p241195421514"></a><strong id="b13394189121611"><a name="b13394189121611"></a><a name="b13394189121611"></a>参数</strong></p>
</td>
<td class="cellrowborder" valign="top" width="20.06%"><p id="p718134643319"><a name="p718134643319"></a><a name="p718134643319"></a><strong id="b1121344133414"><a name="b1121344133414"></a><a name="b1121344133414"></a>插件封装调用</strong></p>
</td>
<td class="cellrowborder" valign="top" width="37.15%"><p id="p456074203111"><a name="p456074203111"></a><a name="p456074203111"></a><strong id="b53969913165"><a name="b53969913165"></a><a name="b53969913165"></a>作用</strong></p>
</td>
</tr>
<tr id="row1556014413312"><td class="cellrowborder" valign="top" width="24.67%"><p id="p27892194541"><a name="p27892194541"></a><a name="p27892194541"></a>JobServiceHandler::AddNewJob</p>
</td>
<td class="cellrowborder" valign="top" width="18.12%"><p id="p341275419157"><a name="p341275419157"></a><a name="p341275419157"></a>list&lt;SubJob&gt; jobs</p>
</td>
<td class="cellrowborder" valign="top" width="20.06%"><p id="p5799172115343"><a name="p5799172115343"></a><a name="p5799172115343"></a>JobService::AddNewJob</p>
</td>
<td class="cellrowborder" valign="top" width="37.15%"><p id="p3783101919315"><a name="p3783101919315"></a><a name="p3783101919315"></a>添加子任务，插件分解任务执行过程中，通过此接口将子任务分给服务端统一管理</p>
</td>
</tr>
<tr id="row19560124123120"><td class="cellrowborder" valign="top" width="24.67%"><p id="p9782131943110"><a name="p9782131943110"></a><a name="p9782131943110"></a>JobServiceHandler::ReportJobDetails</p>
</td>
<td class="cellrowborder" valign="top" width="18.12%"><p id="p1041235417158"><a name="p1041235417158"></a><a name="p1041235417158"></a>SubJobDetails jobInfo</p>
</td>
<td class="cellrowborder" valign="top" width="20.06%"><p id="p25214183419"><a name="p25214183419"></a><a name="p25214183419"></a>JobService::ReportJobDetails</p>
</td>
<td class="cellrowborder" valign="top" width="37.15%"><p id="p8577206432"><a name="p8577206432"></a><a name="p8577206432"></a>上报任务详情，包括进度，处理数据量，任务状态等；</p>
<p id="p1778212197314"><a name="p1778212197314"></a><a name="p1778212197314"></a>运行中的任务5min内必须得有一次上报</p>
</td>
</tr>
<tr id="row856012410314"><td class="cellrowborder" valign="top" width="24.67%"><p id="p5782151912317"><a name="p5782151912317"></a><a name="p5782151912317"></a>JobServiceHandler::ReportCopyAdditionalInfo</p>
</td>
<td class="cellrowborder" valign="top" width="18.12%"><p id="p165761752141715"><a name="p165761752141715"></a><a name="p165761752141715"></a>string jobId,</p>
<p id="p341215411519"><a name="p341215411519"></a><a name="p341215411519"></a>Copy copy</p>
</td>
<td class="cellrowborder" valign="top" width="20.06%"><p id="p1953442110357"><a name="p1953442110357"></a><a name="p1953442110357"></a>JobService::ReportCopyAdditionalInfo</p>
</td>
<td class="cellrowborder" valign="top" width="37.15%"><p id="p11781161963115"><a name="p11781161963115"></a><a name="p11781161963115"></a>上报副本，备份任务完成后上报</p>
</td>
</tr>
<tr id="row054724414550"><td class="cellrowborder" valign="top" width="24.67%"><p id="p554711448557"><a name="p554711448557"></a><a name="p554711448557"></a>JobServiceHandler::QueryPreviousCopy</p>
</td>
<td class="cellrowborder" valign="top" width="18.12%"><p id="p1081845911177"><a name="p1081845911177"></a><a name="p1081845911177"></a>Application application,</p>
<p id="p013820310182"><a name="p013820310182"></a><a name="p013820310182"></a>set&lt;CopyDataType&gt; types,</p>
<p id="p16592182186"><a name="p16592182186"></a><a name="p16592182186"></a>string copyId,</p>
<p id="p15412854191516"><a name="p15412854191516"></a><a name="p15412854191516"></a>string mainJobId</p>
</td>
<td class="cellrowborder" valign="top" width="20.06%"><p id="p1222182923813"><a name="p1222182923813"></a><a name="p1222182923813"></a>JobService::QueryPreviousCopy</p>
</td>
<td class="cellrowborder" valign="top" width="37.15%"><p id="p354716447551"><a name="p354716447551"></a><a name="p354716447551"></a>查询最近的副本</p>
</td>
</tr>
</tbody>
</table>

添加子任务的参数SubJob说明：

```
struct SubJob {
    /** main job id, new sub job belong to main job */
    1:required string jobId,
    /** sub job id, the id is null when adding new sub job, the id is not null when executing sub job */
    2:optional string subJobId,
    /** sub job type */
    3:required SubJobType jobType,
    /** sub job name, one sub job have unique name in main job scope */
    4:required string jobName,
    /** sub job priority, begin with 1, and sub job will execute by priority, the value is null when executing sub job */
    5:optional i32 jobPriority,
    /** sub job execute policy */
    6:optional ExecutePolicy policy,
    /** whether main job will ignore this job executing result, the value is null when executing sub job */
    7:optional bool ignoreFailed,
    /** sub job executing node uuid, backup agent will check when acquiring job */
    8:optional string execNodeId,
    /** extend job information*/
    9:optional string jobInfo
}
```

添加子任务调用举例

![](figures/zh-cn_image_0000002442445801.png)

上报任务详情参数SubJobDetails说明：

```
struct SubJobDetails {
    /** main job id */
    1:required string jobId,
    /** sub job id, for subjob report detail */
    2:optional string subJobId,
    /** job status */
    3:optional SubJobStatus jobStatus,
    /** job additional status, define keyword status as follow:
        application_availabe : during instant restoration, when an application is available, the availability status needs to 
                               be reported to proxy framework
    */
    4:optional string additionalStatus,
    /** job log detail */
    5:optional list<LogDetail> logDetail,
    /** job progress */
    6:optional i32 progress,
    /** job have moved data size, unit KB */
    7:optional i64 dataSize,
    /** job move data speed, unit KB/s */
    8:optional i32 speed,
    /** job extend information */
    9:optional string extendInfo
}
```

上报任务详情调用示例

![](figures/zh-cn_image_0000002408766678.png)

任务状态枚举SubJobStatus说明：

```
enum SubJobStatus {
    /** initilizing */
    INITIALIZING = 0,
    /** running */
    RUNNING = 1,
    /** aborting */
    ABORTING = 2,
    /** complete successfully */
    COMPLETED = 3,
    /** aborted */
    ABORTED = 4,
    /** abort failed. */
    ABORTED_FAILED = 5,
    /** failed */
    FAILED = 6,
    /** job failed, and it can not been retry */
    FAILED_NOTRY = 7,
    /** partial complete successfully */
    PARTIAL_COMPLETED = 13
}
```

正常的任务中，RUNNING状态会被上报多次，COMPLETED上报一次；

注意：任务在运行过程中需要持续上报任务详情，建议1min上报一次；5min内不上报任务详情时Agent会认为此任务处理异常，对任务进行终止处理；

上报副本详情参数Copy说明：

```
struct Copy {
    /** backup copy data format type */
    1:optional CopyFormatType formatType,
    /** backup copy data type */
    2:optional CopyDataType dataType,
    /** backup copy id */
    3:required string id,
    /** backup copy name */
    4:optional string name,
    /** backup copy protect application timestamp, it's requried  when application need support log backup */
    5:optional i64 timestamp,
    /** backup copy application transaction No., it's requried when application need support log backup and application have inner transaction No. */
    6:optional i64 transactionNo,
    /** protect environment, .eg protect vCenter or protect host */
    7:optional ApplicationEnvironment protectEnv,
    /** protect application, .eg protect virtual machine or database */
    8:optional Application protectObject,
    /** protect resource about application, .eg protect vm disk or database datafile */
    9:optional list<ApplicationResource> protectSubObjects,
    /** when image is inner type, path is respository type in backup storage, if the application use multiple filesystem, this field need list */
    10:optional list<StorageRepository> repositories,
    /** additional storage snapshot list information */
    11:optional list<Snapshot> snapshots,
    /** copy extend information */
    12:optional string extendInfo
}
```

上报副本详情使用示例

![](figures/zh-cn_image_0000002442445805.png)

## 4.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002442445729"></a>

Visual studio

## 4.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002442325817"></a>

# 5. 生态插件开发指南<a name="ZH-CN_TOPIC_0000002408926474"></a>




## 5.1. 文件集（丁洋）<a name="ZH-CN_TOPIC_0000002442445737"></a>





### 5.1.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002442445741"></a>

![](figures/zh-cn_image_0000002442445789.png)

### 5.1.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002442325805"></a>

资源接入

<a name="table9182181333516"></a>
<table><thead align="left"><tr id="row51821213203511"><th class="cellrowborder" valign="top" width="19.75%" id="mcps1.1.5.1.1"><p id="p26891030104718"><a name="p26891030104718"></a><a name="p26891030104718"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="16.31%" id="mcps1.1.5.1.2"><p id="p126907304470"><a name="p126907304470"></a><a name="p126907304470"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="24.529999999999998%" id="mcps1.1.5.1.3"><p id="p126908300474"><a name="p126908300474"></a><a name="p126908300474"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="39.410000000000004%" id="mcps1.1.5.1.4"><p id="p1169063010479"><a name="p1169063010479"></a><a name="p1169063010479"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row118216133351"><td class="cellrowborder" valign="top" width="19.75%" headers="mcps1.1.5.1.1 "><p id="p5805182905417"><a name="p5805182905417"></a><a name="p5805182905417"></a>ListApplicationResourceV2</p>
</td>
<td class="cellrowborder" valign="top" width="16.31%" headers="mcps1.1.5.1.2 "><p id="p158581145205417"><a name="p158581145205417"></a><a name="p158581145205417"></a>ResourceResultByPage&amp;  returnValue</p>
<p id="p1285812458547"><a name="p1285812458547"></a><a name="p1285812458547"></a>const ListResourceRequest&amp; request</p>
</td>
<td class="cellrowborder" valign="top" width="24.529999999999998%" headers="mcps1.1.5.1.3 "><p id="p24251656202317"><a name="p24251656202317"></a><a name="p24251656202317"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.410000000000004%" headers="mcps1.1.5.1.4 "><p id="p13182121317356"><a name="p13182121317356"></a><a name="p13182121317356"></a>获取环境中的资源，例如目录和文件</p>
</td>
</tr>
</tbody>
</table>

返回值ResourceResultByPage说明：

```
struct ResourceResultByPage {
    /** resource elements list */
    1:required list<ApplicationResource> items,
    /** current page no */
    2:required i32 pageNo,
    /** maximum number of elements in one page */
    3:required i32 pageSize,
    /** total page number */
    4:required i32 pages,
    /** total elements number */
    5:required i32 total
}
```

备份

<a name="table15458276152"></a>
<table><thead align="left"><tr id="row94582721515"><th class="cellrowborder" valign="top" width="19.99%" id="mcps1.1.5.1.1"><p id="p1646182717159"><a name="p1646182717159"></a><a name="p1646182717159"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="16.509999999999998%" id="mcps1.1.5.1.2"><p id="p1146727141516"><a name="p1146727141516"></a><a name="p1146727141516"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="23.97%" id="mcps1.1.5.1.3"><p id="p164612274155"><a name="p164612274155"></a><a name="p164612274155"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="39.53%" id="mcps1.1.5.1.4"><p id="p446127101516"><a name="p446127101516"></a><a name="p446127101516"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row20800748131916"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p148332382015"><a name="p148332382015"></a><a name="p148332382015"></a>CommonJobFactory()</p>
</td>
<td class="cellrowborder" valign="top" width="16.509999999999998%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="23.97%" headers="mcps1.1.5.1.3 "><p id="p12800448181917"><a name="p12800448181917"></a><a name="p12800448181917"></a>src/AppPlugins/file/src/job/CommonJobFactory.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p2080014811196"><a name="p2080014811196"></a><a name="p2080014811196"></a>将成员函数绑定到 CommonJobFactory 的实例上，使对应的插件服务成为可调用的对象</p>
</td>
</tr>
<tr id="row623913310239"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p67896331239"><a name="p67896331239"></a><a name="p67896331239"></a>JobFactoryBase* CreateFactory()</p>
</td>
<td class="cellrowborder" valign="top" width="16.509999999999998%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="23.97%" headers="mcps1.1.5.1.3 "><p id="p132401033122312"><a name="p132401033122312"></a><a name="p132401033122312"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p624063311235"><a name="p624063311235"></a><a name="p624063311235"></a>创建插件工厂对象</p>
</td>
</tr>
<tr id="row94632712151"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p168938134516"><a name="p168938134516"></a><a name="p168938134516"></a>CheckBackupJobType</p>
</td>
<td class="cellrowborder" valign="top" width="16.509999999999998%" headers="mcps1.1.5.1.2 "><p id="p97918154455"><a name="p97918154455"></a><a name="p97918154455"></a>ActionResult&amp; returnValue,</p>
<p id="p12795153455"><a name="p12795153455"></a><a name="p12795153455"></a>const AppProtect::BackupJob&amp; job</p>
</td>
<td class="cellrowborder" valign="top" width="23.97%" headers="mcps1.1.5.1.3 "><p id="p164682717157"><a name="p164682717157"></a><a name="p164682717157"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p34612771518"><a name="p34612771518"></a><a name="p34612771518"></a>检查任务类型，增量备份或者全量备份</p>
</td>
</tr>
<tr id="row174622731513"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p18392255204515"><a name="p18392255204515"></a><a name="p18392255204515"></a>AllowBackupInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="16.509999999999998%" headers="mcps1.1.5.1.2 "><p id="p18334120114616"><a name="p18334120114616"></a><a name="p18334120114616"></a>ActionResult&amp; returnValue,</p>
<p id="p433413015460"><a name="p433413015460"></a><a name="p433413015460"></a>const AppProtect::BackupJob&amp; job</p>
</td>
<td class="cellrowborder" valign="top" width="23.97%" headers="mcps1.1.5.1.3 "><p id="p446122717157"><a name="p446122717157"></a><a name="p446122717157"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p1146172711511"><a name="p1146172711511"></a><a name="p1146172711511"></a>插件是否可以执行备份任务</p>
</td>
</tr>
<tr id="row7461427121510"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p15682151012469"><a name="p15682151012469"></a><a name="p15682151012469"></a>AllowBackupSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="16.509999999999998%" headers="mcps1.1.5.1.2 "><p id="p32462019164610"><a name="p32462019164610"></a><a name="p32462019164610"></a>ActionResult&amp; returnValue,</p>
<p id="p1424611954610"><a name="p1424611954610"></a><a name="p1424611954610"></a>const AppProtect::BackupJob&amp; job</p>
<p id="p5579172818463"><a name="p5579172818463"></a><a name="p5579172818463"></a>const AppProtect::SubJob&amp; subJob</p>
</td>
<td class="cellrowborder" valign="top" width="23.97%" headers="mcps1.1.5.1.3 "><p id="p164613278153"><a name="p164613278153"></a><a name="p164613278153"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p04610275154"><a name="p04610275154"></a><a name="p04610275154"></a>插件是否可以执行备份子任务</p>
</td>
</tr>
</tbody>
</table>

恢复

<a name="table8592514171816"></a>
<table><thead align="left"><tr id="row7592121410181"><th class="cellrowborder" valign="top" width="19.99%" id="mcps1.1.5.1.1"><p id="p9592171481817"><a name="p9592171481817"></a><a name="p9592171481817"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="16.619999999999997%" id="mcps1.1.5.1.2"><p id="p6592151417185"><a name="p6592151417185"></a><a name="p6592151417185"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="23.86%" id="mcps1.1.5.1.3"><p id="p15921814151816"><a name="p15921814151816"></a><a name="p15921814151816"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="39.53%" id="mcps1.1.5.1.4"><p id="p1559241410183"><a name="p1559241410183"></a><a name="p1559241410183"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row8775113624614"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p139601644134618"><a name="p139601644134618"></a><a name="p139601644134618"></a>CommonJobFactory()</p>
</td>
<td class="cellrowborder" valign="top" width="16.619999999999997%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="23.86%" headers="mcps1.1.5.1.3 "><p id="p119601444154618"><a name="p119601444154618"></a><a name="p119601444154618"></a>src/AppPlugins/file/src/job/CommonJobFactory.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p1496084484610"><a name="p1496084484610"></a><a name="p1496084484610"></a>将成员函数绑定到 CommonJobFactory 的实例上，使对应的插件服务成为可调用的对象</p>
</td>
</tr>
<tr id="row135921014101815"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p198232012112418"><a name="p198232012112418"></a><a name="p198232012112418"></a>JobFactoryBase* CreateFactory()</p>
</td>
<td class="cellrowborder" valign="top" width="16.619999999999997%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="23.86%" headers="mcps1.1.5.1.3 "><p id="p1082219128247"><a name="p1082219128247"></a><a name="p1082219128247"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p980911212246"><a name="p980911212246"></a><a name="p980911212246"></a>创建工厂实例</p>
</td>
</tr>
<tr id="row1359291451810"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p106533593212"><a name="p106533593212"></a><a name="p106533593212"></a>AllowRestoreInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="16.619999999999997%" headers="mcps1.1.5.1.2 "><p id="p16592151461811"><a name="p16592151461811"></a><a name="p16592151461811"></a>ActionResult&amp; returnValue,</p>
<p id="p359281471819"><a name="p359281471819"></a><a name="p359281471819"></a>const AppProtect::BackupJob&amp; job</p>
</td>
<td class="cellrowborder" valign="top" width="23.86%" headers="mcps1.1.5.1.3 "><p id="p5592161491810"><a name="p5592161491810"></a><a name="p5592161491810"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p1359210147184"><a name="p1359210147184"></a><a name="p1359210147184"></a>插件是否可以执行恢复任务</p>
</td>
</tr>
<tr id="row155925143184"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p1059321461818"><a name="p1059321461818"></a><a name="p1059321461818"></a>AllowRestoreSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="16.619999999999997%" headers="mcps1.1.5.1.2 "><p id="p65935149183"><a name="p65935149183"></a><a name="p65935149183"></a>ActionResult&amp; returnValue,</p>
<p id="p17593414131820"><a name="p17593414131820"></a><a name="p17593414131820"></a>const AppProtect::BackupJob&amp; job</p>
<p id="p8593171416186"><a name="p8593171416186"></a><a name="p8593171416186"></a>const AppProtect::SubJob&amp; subJob</p>
</td>
<td class="cellrowborder" valign="top" width="23.86%" headers="mcps1.1.5.1.3 "><p id="p165931146185"><a name="p165931146185"></a><a name="p165931146185"></a>src/AppPlugins/file/src/job/FilePlugin.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p2593714101814"><a name="p2593714101814"></a><a name="p2593714101814"></a>插件是否可以执行恢复子任务</p>
</td>
</tr>
</tbody>
</table>

返回值ActionResult说明：

```
struct ActionResult
{
    /** execute result
        0   - success               : plugin or proxy framework executes successfully
        100 - continue              : plugin or proxy framework executes successfully, client need to perform this operation continue
        101 - busy                  : plugin or proxy framework is busy, client should perform this operation after a period of time
        200 - internal error        : an internal error occurred in the plugin or proxy framework
     */
    1:required i32 code,
    /** business error code, this error code is need to applied in OMRP */
    2:optional i64 bodyErr,
    /** return result message, message maybe contain failed result */
    3:optional string message
    /** business error parameter */
    4:optional list<string> bodyErrParams
}
```

文件集插件备份任务执行流程

<a name="table8400141319110"></a>
<table><thead align="left"><tr id="row84017139110"><th class="cellrowborder" valign="top" width="17.82%" id="mcps1.1.5.1.1"><p id="p3401213617"><a name="p3401213617"></a><a name="p3401213617"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="12.85%" id="mcps1.1.5.1.2"><p id="p184011613812"><a name="p184011613812"></a><a name="p184011613812"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="29.799999999999997%" id="mcps1.1.5.1.3"><p id="p040171313115"><a name="p040171313115"></a><a name="p040171313115"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="39.53%" id="mcps1.1.5.1.4"><p id="p64013131210"><a name="p64013131210"></a><a name="p64013131210"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row250812447297"><td class="cellrowborder" valign="top" width="17.82%" headers="mcps1.1.5.1.1 "><p id="p395068122010"><a name="p395068122010"></a><a name="p395068122010"></a>PrerequisiteJob</p>
</td>
<td class="cellrowborder" valign="top" width="12.85%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="29.799999999999997%" headers="mcps1.1.5.1.3 "><p id="p9508114410294"><a name="p9508114410294"></a><a name="p9508114410294"></a>src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p185081444132913"><a name="p185081444132913"></a><a name="p185081444132913"></a>执行前置任务，例如打快照等</p>
</td>
</tr>
<tr id="row893394718293"><td class="cellrowborder" valign="top" width="17.82%" headers="mcps1.1.5.1.1 "><p id="p21414269209"><a name="p21414269209"></a><a name="p21414269209"></a>GenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="12.85%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="29.799999999999997%" headers="mcps1.1.5.1.3 "><p id="p793344710298"><a name="p793344710298"></a><a name="p793344710298"></a>src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p693374710291"><a name="p693374710291"></a><a name="p693374710291"></a>生成子任务，调用scanner对保护路径进行扫描</p>
</td>
</tr>
<tr id="row36043893013"><td class="cellrowborder" valign="top" width="17.82%" headers="mcps1.1.5.1.1 "><p id="p131637297203"><a name="p131637297203"></a><a name="p131637297203"></a>ExecuteSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="12.85%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="29.799999999999997%" headers="mcps1.1.5.1.3 "><p id="p860488163015"><a name="p860488163015"></a><a name="p860488163015"></a>src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p96041383309"><a name="p96041383309"></a><a name="p96041383309"></a>执行子任务，进行备份</p>
</td>
</tr>
<tr id="row74837106307"><td class="cellrowborder" valign="top" width="17.82%" headers="mcps1.1.5.1.1 "><p id="p94044322204"><a name="p94044322204"></a><a name="p94044322204"></a>PostJob</p>
</td>
<td class="cellrowborder" valign="top" width="12.85%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="29.799999999999997%" headers="mcps1.1.5.1.3 "><p id="p948351018308"><a name="p948351018308"></a><a name="p948351018308"></a>src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p1448314102301"><a name="p1448314102301"></a><a name="p1448314102301"></a>执行后置任务，清理残留</p>
</td>
</tr>
<tr id="row8542161893011"><td class="cellrowborder" valign="top" width="17.82%" headers="mcps1.1.5.1.1 "><p id="p114011513912"><a name="p114011513912"></a><a name="p114011513912"></a>CheckBackupJobType</p>
</td>
<td class="cellrowborder" valign="top" width="12.85%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="29.799999999999997%" headers="mcps1.1.5.1.3 "><p id="p240119137113"><a name="p240119137113"></a><a name="p240119137113"></a>src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp</p>
</td>
<td class="cellrowborder" valign="top" width="39.53%" headers="mcps1.1.5.1.4 "><p id="p1140119131316"><a name="p1140119131316"></a><a name="p1140119131316"></a>检查任务类型，检查是否需要增量转全量</p>
</td>
</tr>
</tbody>
</table>

### 5.1.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002408766646"></a>

Windows: Visual studio

Linux: VScode等文本编辑器

### 5.1.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002408926478"></a>

Windows编译

以新加demo为例，需要修改src\\AppPlugins\\file\\vsprj\\build\\FilePlugin\\FilePlugin.vcxproj 项目工程文件。

将新增文件加入编译选项中。

```
<ItemGroup>
    ......
    <ClCompile Include="..\..\..\AppPlugins\file\src\common\demo\DemoCommonService.cpp" />
    <ClCompile Include="..\..\..\AppPlugins\file\src\file_service\demo_backup\DemoBackup.cpp" />
</ItemGroup>
```

将新增文件加入依赖项

```
<AdditionalIncludeDirectories>
    ......
    ..\..\..\AppPlugins\file\src\common\demo;
    ..\..\..\AppPlugins\file\src\file_service\demo_backup;
</AdditionalIncludeDirectories>
```

Linux编译

以新加demo为例，需要对原有的CmakeList.txt进行修改，主要包括

/src/AppPlugions/file/src/common/demo/CmakeList.txt --新增

```
可以参照/src/AppPlugions/file/src/common/host/CmakeList.txt，对新的工程文件进行设置
```

/src/AppPlugions/file/src/file\_service/demo\_backup/CmakeList.txt --新增

```
可以参照/src/AppPlugions/file/src/file_service/host_backup/CmakeList.txt，，对新的工程文件进行设置
```

/src/AppPlugions/file/src/job/CmakeList.txt --修改

需要在链接的对象中增加新增的插件对象

```
target_link_libraries(job_obj
    PRIVATE
    common_dep
    host_obj
    host_restore_obj
    host_backup_obj
    host_archive_restore_obj
    demo_obj（新增）
    demo_backup_obj（新增）
)
```

/src/AppPlugions/file/src/CmakeList.txt --修改

需要在链接的对象中增加新增的插件对象

```
target_link_libraries(file_plugin
    PRIVATE
    app_service_obj
    common_dep
    job_obj
    utility_obj
    application_obj
    safe_cmplib
    host_obj
    host_backup_obj
    host_restore_obj
    host_livemount_obj
    host_index_obj
    host_archive_restore_obj
    snapshot_provider_obj
    component_obj
    demo_obj（新增）
    demo_backup_obj（新增）
    Scanner
    Backup
    pluginsdk
)
```

## 5.2. 数据库（赵震宇）<a name="ZH-CN_TOPIC_0000002408926486"></a>

数据库代码整体调用链如下图所示

**图 1**  数据库调用链<a name="fig548141612397"></a>  
![](figures/数据库调用链.png "数据库调用链")





### 5.2.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002408766602"></a>

数据库插件源码放置在/code/src/AppPlugins/database/applications目录下，主要涉及目录：conf、具体数据库插件代码目录

-   conf：对接数据库框架，主要定义了主要接口对应的执行脚本的路径和参数信息
-   其他目录：数据库插件具体代码实现

具体代码结构如下所示

![](figures/zh-cn_image_0000002442325841.png)

### 5.2.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002442325813"></a>

数据库框架接收来自Agent的任务请求后，根据配置文件（conf文件）中预先定义的接口与Python脚本之间的映射关系，定位到对应的脚本，并调用该脚本进行执行。

插件流程图

![](figures/zh-cn_image_0000002442325877.png)

5.2.2.1 资源接入

**表 1**  配置文件

<a name="table9182181333516"></a>
<table><thead align="left"><tr id="row51821213203511"><th class="cellrowborder" valign="top" width="7.99%" id="mcps1.2.5.1.1"><p id="p3401213617"><a name="p3401213617"></a><a name="p3401213617"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="28.07%" id="mcps1.2.5.1.2"><p id="p184011613812"><a name="p184011613812"></a><a name="p184011613812"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.2.5.1.3"><p id="p040171313115"><a name="p040171313115"></a><a name="p040171313115"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.2.5.1.4"><p id="p64013131210"><a name="p64013131210"></a><a name="p64013131210"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row118216133351"><td class="cellrowborder" valign="top" width="7.99%" headers="mcps1.2.5.1.1 "><p id="p1185363614366"><a name="p1185363614366"></a><a name="p1185363614366"></a>CheckApplication</p>
</td>
<td class="cellrowborder" valign="top" width="28.07%" headers="mcps1.2.5.1.2 "><p id="p855523414474"><a name="p855523414474"></a><a name="p855523414474"></a>"CheckApplication": {</p>
<p id="p12555183411473"><a name="p12555183411473"></a><a name="p12555183411473"></a>"linux": {</p>
<p id="p9555133464714"><a name="p9555133464714"></a><a name="p9555133464714"></a>"action": "tpops/gaussdb/tpops_gaussdb.py CheckApplication",</p>
<p id="p9555934194718"><a name="p9555934194718"></a><a name="p9555934194718"></a>"progress": ""</p>
<p id="p16555153415474"><a name="p16555153415474"></a><a name="p16555153415474"></a>}</p>
<p id="p255563484714"><a name="p255563484714"></a><a name="p255563484714"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.2.5.1.3 "><p id="p24251656202317"><a name="p24251656202317"></a><a name="p24251656202317"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.2.5.1.4 "><p id="p13182121317356"><a name="p13182121317356"></a><a name="p13182121317356"></a>检查数据库连通性接口</p>
</td>
</tr>
</tbody>
</table>

接口实现

```
def check_application(req_id, job_id, sub_id, data):
    """
    req_id: 请求id
    job_id: 任务id
    sub_id: 子任务id
    data:
    通用接口: 检查项目连通性
    """
    log.info(f"step 1-1: start to check application.")
    check_output = ActionResult(code=ExecuteResultEnum.SUCCESS)
    # 组装资源接入请求体
    EnvName.IAM_USERNAME = "appEnv_auth_authKey"
    EnvName.IAM_PASSWORD = "appEnv_auth_authPwd"
    param_inst = ResourceParam(req_id)
    # 业务地址: endpoint地址
    project_addr = param_inst.get_business_addr()
    project_port = param_inst.get_business_port()
    if not is_valid_port(project_port):
        log.info("invalid port")
        raise Exception("invalid port")
    if not is_valid_ip(project_addr):
        log.info("invalid ip")
        raise Exception("invalid ip")
    address = f"https://{project_addr}:{project_port}"
    fun_inst = ResourceInfo(req_id, address)
    if not fun_inst.db_version:
        log.error("Failed get db_version!")
        check_output.code = ExecuteResultEnum.INTERNAL_ERROR
        check_output.body_err = ErrorCode.ERR_RESOURCE_ABILITY.value
        check_output.message = "tpops_password_error"
        output_result_file(req_id, check_output.dict(by_alias=True))
        return True
    # 获取token
    log.info(f"start to request for token")
    token = fun_inst.get_token_info()
    if not token:
        log.warning("Failed get Token!")
        check_output.code = ExecuteResultEnum.INTERNAL_ERROR
        check_output.body_err = ErrorCode.ERR_RESOURCE_ABILITY.value
        check_output.message = "Check application failed!"
        output_result_file(req_id, check_output.dict(by_alias=True))
        return True
    output_result_file(req_id, check_output.dict(by_alias=True))
    log.info(f"step 1-1: end to check application.")
    return True
```

<a name="table13821163218718"></a>
<table><thead align="left"><tr id="row18821183219720"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p182113210717"><a name="p182113210717"></a><a name="p182113210717"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="25.89%" id="mcps1.1.5.1.2"><p id="p382116323713"><a name="p382116323713"></a><a name="p382116323713"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="37.14%" id="mcps1.1.5.1.3"><p id="p1882210325717"><a name="p1882210325717"></a><a name="p1882210325717"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p118225321710"><a name="p118225321710"></a><a name="p118225321710"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row082212325714"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p178225321775"><a name="p178225321775"></a><a name="p178225321775"></a>QueryCluster</p>
</td>
<td class="cellrowborder" valign="top" width="25.89%" headers="mcps1.1.5.1.2 "><p id="p198831131387"><a name="p198831131387"></a><a name="p198831131387"></a>"QueryCluster": {</p>
<p id="p48831431089"><a name="p48831431089"></a><a name="p48831431089"></a>"linux": {</p>
<p id="p1488314320818"><a name="p1488314320818"></a><a name="p1488314320818"></a>"action": "tpops/gaussdb/tpops_gaussdb.py QueryCluster",</p>
<p id="p38841731811"><a name="p38841731811"></a><a name="p38841731811"></a>"progress": ""</p>
<p id="p188841037816"><a name="p188841037816"></a><a name="p188841037816"></a>}</p>
<p id="p10884135819"><a name="p10884135819"></a><a name="p10884135819"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="37.14%" headers="mcps1.1.5.1.3 "><p id="p128221232878"><a name="p128221232878"></a><a name="p128221232878"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p26194371195"><a name="p26194371195"></a><a name="p26194371195"></a>查询项目版本</p>
</td>
</tr>
</tbody>
</table>

```
def query_cluster(req_id, job_id, sub_id, data):
    """
    req_id: 请求id
    job_id: 任务id
    sub_id: 子任务id
    data:
    通用接口: 查询项目版本
    """
    log.info(f"step 1-2: start to query_cluster.")
    log_detail = LogDetail(logInfo="plugin_task_subjob_success_label",
                           logLevel=LogLevel.INFO)
    report_job_details(req_id,
                       SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, logDetail=[log_detail],
                                     taskStatus=SubJobStatusEnum.COMPLETED.value))
    log.info(f"step 1-2: end to query_cluster.")
    return True
```

<a name="table1416883920120"></a>
<table><thead align="left"><tr id="row1916803917116"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p1116873911115"><a name="p1116873911115"></a><a name="p1116873911115"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p51681839015"><a name="p51681839015"></a><a name="p51681839015"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p1168339812"><a name="p1168339812"></a><a name="p1168339812"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p716843917114"><a name="p716843917114"></a><a name="p716843917114"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row6168153916120"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p1616812391111"><a name="p1616812391111"></a><a name="p1616812391111"></a>ListApplicationResourceV2</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p13768931725"><a name="p13768931725"></a><a name="p13768931725"></a>"ListApplicationResourceV2": {</p>
<p id="p207681131210"><a name="p207681131210"></a><a name="p207681131210"></a>"linux": {</p>
<p id="p17681331823"><a name="p17681331823"></a><a name="p17681331823"></a>"action": "tpops/gaussdb/tpops_gaussdb.py ListApplicationResourceV2",</p>
<p id="p376873420"><a name="p376873420"></a><a name="p376873420"></a>"progress": ""</p>
<p id="p87681831722"><a name="p87681831722"></a><a name="p87681831722"></a>}</p>
<p id="p37681312218"><a name="p37681312218"></a><a name="p37681312218"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p21681739317"><a name="p21681739317"></a><a name="p21681739317"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p16187181714212"><a name="p16187181714212"></a><a name="p16187181714212"></a><span>资源扫描接口，可以返回另外的资源信息</span></p>
</td>
</tr>
</tbody>
</table>

接口实现

```
def list_application_v2(req_id, job_id, sub_id, data):
    """
    req_id: 请求id
    job_id: 任务id
    sub_id: 子任务id
    data:
    通用接口: 查询实例列表
    """
    log.info(f"step 1-3: start to list application v2.")
    check_output = ActionResult(code=ExecuteResultEnum.SUCCESS)
    # 组装资源接入执行体
    EnvName.IAM_USERNAME = "appEnv_auth_authKey"
    EnvName.IAM_PASSWORD = "appEnv_auth_authPwd"
    log.info(f"succeed: {EnvName.IAM_USERNAME}_{req_id}")
    param_inst = ResourceParam(req_id)
    # 业务地址: endpoint地址
    business_addr = param_inst.get_business_addr()
    business_port = param_inst.get_business_port()
    address = f"https://{business_addr}:{business_port}"
    fun_inst = ResourceInfo(req_id, address)
    # 查询实例列表
    offset = 0
    response = ListAppV2Response()
    while True:
        try:
            resource = fun_inst.get_instance_json(offset)
        except Exception as err:
            log.error(f"List application failed for {err.error_message}")
            check_output.code = ExecuteResultEnum.INTERNAL_ERROR
            check_output.body_err = ErrorCode.ERR_RESOURCE_ABILITY.value
            check_output.message = "List application failed!"
            output_result_file(req_id, check_output.dict(by_alias=True))
        cur_instance_num = len(resource.get("instances", []))
        response.total += cur_instance_num
        log.info(f"current instances number: {cur_instance_num}")
        for instance in resource.get("instances", []):
            add_resource_info(response, instance, fun_inst)
        offset += QUERY_SIZE
        if cur_instance_num < QUERY_SIZE:
            log.info(f"step 1-3: list_application_v2_result break")
            break
    log.info(f"step 1-3: list_application_v2_result: {response}")
    output_result_file(req_id, response.dict(by_alias=True))
    log.info(f"step 1-3: end to list application v2.")
    return True
```

5.2.2.2 备份

<a name="table1744594318203"></a>
<table><thead align="left"><tr id="row1544524312203"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p18445043172017"><a name="p18445043172017"></a><a name="p18445043172017"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p944514372014"><a name="p944514372014"></a><a name="p944514372014"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p18445174317206"><a name="p18445174317206"></a><a name="p18445174317206"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p1844564342018"><a name="p1844564342018"></a><a name="p1844564342018"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row8445143202012"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p8445114362016"><a name="p8445114362016"></a><a name="p8445114362016"></a>AllowBackupInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p66641815418"><a name="p66641815418"></a><a name="p66641815418"></a>"AllowBackupInLocalNode": {</p>
<p id="p106621825418"><a name="p106621825418"></a><a name="p106621825418"></a>"linux": {</p>
<p id="p96613180540"><a name="p96613180540"></a><a name="p96613180540"></a>"action": "tpops/gaussdb/tpops_gaussdb.py AllowBackupInLocalNode",</p>
<p id="p166181855412"><a name="p166181855412"></a><a name="p166181855412"></a>"progress": ""</p>
<p id="p266201865413"><a name="p266201865413"></a><a name="p266201865413"></a>}</p>
<p id="p66651845413"><a name="p66651845413"></a><a name="p66651845413"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p644514314208"><a name="p644514314208"></a><a name="p644514314208"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p8778422546"><a name="p8778422546"></a><a name="p8778422546"></a>判断是否允许本地运行</p>
</td>
</tr>
<tr id="row8497162511715"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p13453133416716"><a name="p13453133416716"></a><a name="p13453133416716"></a>AllowBackupSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p94531534778"><a name="p94531534778"></a><a name="p94531534778"></a>"AllowBackupSubJobInLocalNode": {</p>
<p id="p16453143412710"><a name="p16453143412710"></a><a name="p16453143412710"></a>"linux": {</p>
<p id="p1045319341078"><a name="p1045319341078"></a><a name="p1045319341078"></a>"action": "tpops/gaussdb/tpops_gaussdb.py AllowBackupSubJobInLocalNode",</p>
<p id="p16453434975"><a name="p16453434975"></a><a name="p16453434975"></a>"progress": ""</p>
<p id="p34536346713"><a name="p34536346713"></a><a name="p34536346713"></a>}</p>
<p id="p545373415711"><a name="p545373415711"></a><a name="p545373415711"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p445311341720"><a name="p445311341720"></a><a name="p445311341720"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p184539342719"><a name="p184539342719"></a><a name="p184539342719"></a>判断是否允许本地运行</p>
</td>
</tr>
</tbody>
</table>

```
def allow_backup_in_local_node(req_id, job_id, sub_job_id):
    """
    功能描述：是否允许本地运行, 业务目前不需要实现, 主任务执行
    参数：
    @req_id： 请求ID
    @job_id： 主任务任务ID
    @sub_job_id： 子任务ID
    返回值：
    """
    log.info(
        f'step 1: execute allow_backup_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
    param_inst = ResourceParam(req_id)
    _ = param_inst.get_param()
    EnvName.IAM_USERNAME = "job_protectEnv_auth_authKey"
    EnvName.IAM_PASSWORD = "job_protectEnv_auth_authPwd"
    response = ActionResponse(code=ExecuteResultEnum.SUCCESS)
    output_result_file(req_id, response.dict(by_alias=True))
    log.info(f"step 1: execute AllowBackupInLocalNode interface success")
    return True
```

<a name="table202741832931"></a>
<table><thead align="left"><tr id="row132747321930"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p6274432734"><a name="p6274432734"></a><a name="p6274432734"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p127410321534"><a name="p127410321534"></a><a name="p127410321534"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p62741321037"><a name="p62741321037"></a><a name="p62741321037"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p22741321839"><a name="p22741321839"></a><a name="p22741321839"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row62742327317"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p8791197389"><a name="p8791197389"></a><a name="p8791197389"></a>CheckBackupJobType</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p10638154951315"><a name="p10638154951315"></a><a name="p10638154951315"></a>"CheckBackupJobType": {</p>
<p id="p36386495134"><a name="p36386495134"></a><a name="p36386495134"></a>"linux": {</p>
<p id="p1463816493131"><a name="p1463816493131"></a><a name="p1463816493131"></a>"action": "tpops/gaussdb/tpops_gaussdb.py CheckBackupJobType",</p>
<p id="p1663874919135"><a name="p1663874919135"></a><a name="p1663874919135"></a>"progress": ""</p>
<p id="p96381549171312"><a name="p96381549171312"></a><a name="p96381549171312"></a>}</p>
<p id="p863884991319"><a name="p863884991319"></a><a name="p863884991319"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p142741232536"><a name="p142741232536"></a><a name="p142741232536"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p1397652919154"><a name="p1397652919154"></a><a name="p1397652919154"></a>检查增量备份是否转全量</p>
</td>
</tr>
</tbody>
</table>

```
def check_backup_job_type(req_id, job_id, sub_id, json_param):
    """
    功能描述：检查增量备份是否转全量
    参数：
    @req_id： 请求ID
    @job_id： 主任务任务ID
    返回值：
    """
    log.info(
        f'step 2-1: start execute backup_gen_sub_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
    param_inst = ResourceParam(req_id)
    param = param_inst.get_param()
    backup_inst = BackUp(req_id, job_id, sub_id, json_param, param)
    backup_inst.check_backup_job_type()
    log.info(f'end to check_backup_job_type')
```

<a name="table3546155417193"></a>
<table><thead align="left"><tr id="row11546854181916"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p054655431917"><a name="p054655431917"></a><a name="p054655431917"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p354795421913"><a name="p354795421913"></a><a name="p354795421913"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p195475546196"><a name="p195475546196"></a><a name="p195475546196"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p6547195421912"><a name="p6547195421912"></a><a name="p6547195421912"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1054735411195"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p17547125491915"><a name="p17547125491915"></a><a name="p17547125491915"></a>BackupPrerequisite</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p43896616259"><a name="p43896616259"></a><a name="p43896616259"></a>"BackupPrerequisite": {</p>
<p id="p173891567256"><a name="p173891567256"></a><a name="p173891567256"></a>"linux": {</p>
<p id="p1338912615258"><a name="p1338912615258"></a><a name="p1338912615258"></a>"action": "tpops/gaussdb/tpops_gaussdb.py BackupPrerequisite",</p>
<p id="p1438976112519"><a name="p1438976112519"></a><a name="p1438976112519"></a>"progress": "tpops/gaussdb/tpops_gaussdb.py BackupPrerequisiteProgress"</p>
<p id="p83891463254"><a name="p83891463254"></a><a name="p83891463254"></a>}</p>
<p id="p93892068256"><a name="p93892068256"></a><a name="p93892068256"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p15473541199"><a name="p15473541199"></a><a name="p15473541199"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p14547105417196"><a name="p14547105417196"></a><a name="p14547105417196"></a>备份前置任务, 主任务执行</p>
</td>
</tr>
</tbody>
</table>

```
def backup_pre_job(req_id, job_id, sub_id, json_param):
    """
    功能描述：备份前置任务, 主任务执行, 检查参数是否符合要求, 配置roach映射关系
    参数：
     @req_id： 请求ID
     @job_id： 主任务任务ID
    返回值：
    """
    log.info(f'step 2-2: execute backup_pre_job,req_id:{req_id} job_id:{job_id}, json_param:{json_param}')
    response = ActionResponse()
    # 1、验证参数
    try:
        file_content = tpops_parse_param_with_jsonschema(req_id)
    except Exception as exception:
        GaussDBBackupService.set_error_response(response)
        log.error(exception, exc_info=True)
        output_result_file(req_id, response.dict(by_alias=True))
        return False
    # 2、配置roach映射关系
    output_result_file(req_id, response.dict(by_alias=True))
    try:
        backup_inst = BackUp(req_id, job_id, sub_id, json_param, file_content)
    except Exception as ex:
        log.info(f'An exception occurred while executing the pre-task.')
        error_code = ResourceInfo.deal_with_error_message(ex.args[0])
        log_detail = LogDetail(logInfo="plugin_execute_prerequisit_task_fail_label", log_info_param=[sub_id],
                               logLevel=LogLevel.ERROR, logDetail=error_code)
        sub_dict = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, logDetail=[log_detail],
                                 taskStatus=SubJobStatusEnum.FAILED.value)
        report_job_details(req_id, sub_dict.dict(by_alias=True))
        return False
    cache_area = backup_inst.get_cache_path()
    try:
        result = backup_inst.backup_pre_job()
    except Exception as err:
        log.error(f"backup pre job failed, err: {err}")
        result = False
    if result:
        log.info(f"backup pre job currently in progress.")
        result_file = os.path.join(cache_area, "BackupPrerequisiteProgress")
        pathlib.Path(result_file).touch()
    else:
        log.error(f"backup pre job failed")
        result_file = os.path.join(cache_area, "BackupPrerequisiteFailProgress")
        pathlib.Path(result_file).touch()
    log.info(f'step 2-2: finish to execute backup_pre_job,req_id:{req_id} job_id:{job_id}')
    return True
```

<a name="table208491517192"></a>
<table><thead align="left"><tr id="row17849121713914"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p158499171797"><a name="p158499171797"></a><a name="p158499171797"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p084916171293"><a name="p084916171293"></a><a name="p084916171293"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p284917178919"><a name="p284917178919"></a><a name="p284917178919"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p184931710913"><a name="p184931710913"></a><a name="p184931710913"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1784991720913"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p284919171993"><a name="p284919171993"></a><a name="p284919171993"></a>BackupGenSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p1999531394"><a name="p1999531394"></a><a name="p1999531394"></a>"BackupGenSubJob": {</p>
<p id="p2999931792"><a name="p2999931792"></a><a name="p2999931792"></a>"linux": {</p>
<p id="p13999631592"><a name="p13999631592"></a><a name="p13999631592"></a>"action": "tpops/gaussdb/tpops_gaussdb.py BackupGenSubJob",</p>
<p id="p9999183113914"><a name="p9999183113914"></a><a name="p9999183113914"></a>"progress": ""</p>
<p id="p2999163114913"><a name="p2999163114913"></a><a name="p2999163114913"></a>}</p>
<p id="p109999311190"><a name="p109999311190"></a><a name="p109999311190"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p1684991718916"><a name="p1684991718916"></a><a name="p1684991718916"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p3849717598"><a name="p3849717598"></a><a name="p3849717598"></a>生成备份所需要完成的子任务，如切换备份介质、指定备份工具等等</p>
</td>
</tr>
</tbody>
</table>

```
def backup_gen_sub_job(req_id, job_id, sub_id, json_param):
    """
    功能描述：划分子任务
    参数：
    @req_id： 请求ID
    @job_id： 主任务任务ID
    @sub_id：子任务ID
    @json: 任务参数
    返回值：
    """
    log.info(
        f'start execute backup_gen_sub_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}, '
        f'json_param: {json_param}')
    param_inst = ResourceParam(req_id)
    param = param_inst.get_param()
    backup_inst = BackUp(req_id, job_id, sub_id, json_param, param)
    backup_inst.gen_sub_job()
    return True
```

<a name="table199811434161612"></a>
<table><thead align="left"><tr id="row15981143415169"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p598183481612"><a name="p598183481612"></a><a name="p598183481612"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p109817341168"><a name="p109817341168"></a><a name="p109817341168"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p698118342168"><a name="p698118342168"></a><a name="p698118342168"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p498116341167"><a name="p498116341167"></a><a name="p498116341167"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row9982434131612"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p3230165381611"><a name="p3230165381611"></a><a name="p3230165381611"></a>Backup</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p1013216791711"><a name="p1013216791711"></a><a name="p1013216791711"></a>"Backup": {</p>
<p id="p8132157191710"><a name="p8132157191710"></a><a name="p8132157191710"></a>"linux": {</p>
<p id="p1013213714177"><a name="p1013213714177"></a><a name="p1013213714177"></a>"action": "tpops/gaussdb/tpops_gaussdb.py Backup",</p>
<p id="p1813211751712"><a name="p1813211751712"></a><a name="p1813211751712"></a>"progress": ""</p>
<p id="p201335719172"><a name="p201335719172"></a><a name="p201335719172"></a>}</p>
<p id="p1213317721714"><a name="p1213317721714"></a><a name="p1213317721714"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p129821934151611"><a name="p129821934151611"></a><a name="p129821934151611"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p7982103415166"><a name="p7982103415166"></a><a name="p7982103415166"></a>生成备份所需要完成的子任务，如切换备份介质、指定备份工具、备份等等</p>
</td>
</tr>
</tbody>
</table>

```
def backup(req_id, job_id, sub_id, json):
    log.info(
        f'start backup, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
    output = ActionResult(code=ExecuteResultEnum.SUCCESS)
    EnvName.IAM_USERNAME = "job_protectEnv_auth_authKey"
    EnvName.IAM_PASSWORD = "job_protectEnv_auth_authPwd"
    param_inst = ResourceParam(req_id)
    param = param_inst.get_param()
    backup_inst = BackUp(req_id, job_id, sub_id, json, param)
    result = backup_inst.backup_task()
    if not result:
        output.code = ExecuteResultEnum.INTERNAL_ERROR
    output_result_file(req_id, output.dict(by_alias=True))
    return ExecuteResultEnum.SUCCESS
```

<a name="table1941220494302"></a>
<table><thead align="left"><tr id="row114121849113019"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p1141314913015"><a name="p1141314913015"></a><a name="p1141314913015"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p19413449103015"><a name="p19413449103015"></a><a name="p19413449103015"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p16413849183016"><a name="p16413849183016"></a><a name="p16413849183016"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p12413449153013"><a name="p12413449153013"></a><a name="p12413449153013"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row19413194915304"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p1757136193117"><a name="p1757136193117"></a><a name="p1757136193117"></a>BackupPostJob</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p7217152713320"><a name="p7217152713320"></a><a name="p7217152713320"></a>"BackupPostJob": {</p>
<p id="p62172276326"><a name="p62172276326"></a><a name="p62172276326"></a>"linux": {</p>
<p id="p6217132719324"><a name="p6217132719324"></a><a name="p6217132719324"></a>"action": "tpops/gaussdb/tpops_gaussdb.py BackupPostJob",</p>
<p id="p172171727113217"><a name="p172171727113217"></a><a name="p172171727113217"></a>"progress": "tpops/gaussdb/tpops_gaussdb.py BackupPostJobProgress"</p>
<p id="p1021718270324"><a name="p1021718270324"></a><a name="p1021718270324"></a>}</p>
<p id="p18217122733211"><a name="p18217122733211"></a><a name="p18217122733211"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p174131549173014"><a name="p174131549173014"></a><a name="p174131549173014"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p1141334983019"><a name="p1141334983019"></a><a name="p1141334983019"></a>备份后置任务，</p>
</td>
</tr>
</tbody>
</table>

```
def do_post_job(self):
    log.info(f"step 3-1 start to do post job")
    # 终止xbsa接收数据
    self.delete_xbsa_cache_info()
    if self.verify_end_early_exec():
        return

    # 删除备份过程中进度文件
    try:
        progress_file = os.path.join(self._cache_area, f"progress_{self._job_id}_{self._sub_job_id}")
        if os.path.exists(progress_file):
            os.remove(progress_file)
        else:
            log.info(f'Progress file {progress_file} not exist! failed to delete while doing post job!')
    except Exception:
        log.error("failed to delete while doing post job")
    # 读取任务进度结果
    backup_result = self._json_param_object.get("backupJobResult")
    log.info(f"job result is {backup_result}")
    if backup_result == BackupJobResult.SUCCESS:
        # 删除下次备份转全备标志
        self.delete_next_backup_to_full_flag()
        # 存储上一次copy_id
        self.save_last_id()
        return

    # 增量备份失败场景下，删除backup_key列表中当前的copy_id
    if self.backup_type == BackupTypeEnum.DIFF_BACKUP:
        log.info(f"diff back job failed, delete cur backup key. {self.get_log_comm()}")
        last_full_copy_id = self.get_last_full_copy_id()
        cache_path_parent = Path(self._cache_area).parent
        backup_key_file_meta = os.path.join(cache_path_parent, last_full_copy_id, "meta",
                                            last_full_copy_id, "backup_key")
        previous_backup_keys = read_file(backup_key_file_meta)
        log.info(f"get_old_backup_key backup_key_info: {previous_backup_keys}. {self.get_log_comm()}")
        suffix_pos = previous_backup_keys.rfind(',')
        suffix_copy_id = previous_backup_keys[suffix_pos + 1:]
        cur_backup_keys = previous_backup_keys
        if suffix_copy_id == self._copy_id:
            cur_backup_keys = previous_backup_keys[0: suffix_pos]
        log.info(f"save_new_backup_key backup_key_info: {cur_backup_keys}. {self.get_log_comm()}")
        exec_overwrite_file(backup_key_file_meta, cur_backup_keys)
    # 增量备份失败场景下，删除本次任务cache仓
    for temp_dir in os.listdir(self._cache_area):
        try:
            conf_dir = os.path.join(self._cache_area, temp_dir)
            if os.path.isdir(conf_dir):
                shutil.rmtree(conf_dir)
        except Exception as e:
            log.error(f"Fail to delete dir {os.path.join(self._cache_area, temp_dir)} for {e}."
                      f"main task {self._job_id}, subtask {self._sub_job_id}")
            continue

    # 全备增备失败场景下，删除本次任务data仓/data/{job_id}
    for data_area in self._data_area_list:
        path = os.path.join(data_area, "data", self._job_id)
        log.debug(f"Delete path :{path}")
        shutil.rmtree(path)
    return
```

5.2.2.3 恢复

<a name="table2165201915577"></a>
<table><thead align="left"><tr id="row1716541955714"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p1116591965720"><a name="p1116591965720"></a><a name="p1116591965720"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p316531914573"><a name="p316531914573"></a><a name="p316531914573"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p10165519205714"><a name="p10165519205714"></a><a name="p10165519205714"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p141655192577"><a name="p141655192577"></a><a name="p141655192577"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row4165131955719"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p7165161945717"><a name="p7165161945717"></a><a name="p7165161945717"></a>AllowRestoreInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p116511425917"><a name="p116511425917"></a><a name="p116511425917"></a>"AllowRestoreInLocalNode": {</p>
<p id="p116511485910"><a name="p116511485910"></a><a name="p116511485910"></a>"linux": {</p>
<p id="p865112495914"><a name="p865112495914"></a><a name="p865112495914"></a>"action": "tpops/gaussdb/tpops_gaussdb.py AllowRestoreInLocalNode",</p>
<p id="p96515411591"><a name="p96515411591"></a><a name="p96515411591"></a>"progress": ""</p>
<p id="p1665174195917"><a name="p1665174195917"></a><a name="p1665174195917"></a>}</p>
<p id="p96519415918"><a name="p96519415918"></a><a name="p96519415918"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p31653192579"><a name="p31653192579"></a><a name="p31653192579"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p131651019105715"><a name="p131651019105715"></a><a name="p131651019105715"></a>检查是否允许本地运行</p>
</td>
</tr>
<tr id="row1259075512574"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p1959075525711"><a name="p1959075525711"></a><a name="p1959075525711"></a>AllowRestoreSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p6358171710596"><a name="p6358171710596"></a><a name="p6358171710596"></a>"AllowRestoreSubJobInLocalNode": {</p>
<p id="p635851785911"><a name="p635851785911"></a><a name="p635851785911"></a>"linux": {</p>
<p id="p83581317175917"><a name="p83581317175917"></a><a name="p83581317175917"></a>"action": "tpops/gaussdb/tpops_gaussdb.py AllowRestoreSubJobInLocalNode",</p>
<p id="p735881765911"><a name="p735881765911"></a><a name="p735881765911"></a>"progress": ""</p>
<p id="p1235811173598"><a name="p1235811173598"></a><a name="p1235811173598"></a>}</p>
<p id="p335841755915"><a name="p335841755915"></a><a name="p335841755915"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p10590055105713"><a name="p10590055105713"></a><a name="p10590055105713"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p1659014554572"><a name="p1659014554572"></a><a name="p1659014554572"></a>检查是否允许本地运行</p>
</td>
</tr>
</tbody>
</table>

```
def allow_restore_in_local_node(req_id, job_id, sub_job_id):
    """
    功能描述：是否允许本地运行, 业务目前不需要实现, 主任务执行
    参数：
    @req_id： 请求ID
    @job_id： 主任务任务ID
    @sub_job_id： 子任务ID
    返回值：
    """
    log.info(
        f'step 1: execute allow_restore_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}'
    )
    response = ActionResponse(code=ExecuteResultEnum.SUCCESS)
    output_result_file(req_id, response.dict(by_alias=True))
    log.info(f"step 1: execute AllowRestoreInLocalNode interface success")
    return True
```

<a name="table1193314301848"></a>
<table><thead align="left"><tr id="row139338301247"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p593312301844"><a name="p593312301844"></a><a name="p593312301844"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p4933143011410"><a name="p4933143011410"></a><a name="p4933143011410"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p129333301742"><a name="p129333301742"></a><a name="p129333301742"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p149332309417"><a name="p149332309417"></a><a name="p149332309417"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row093320309416"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p89336303411"><a name="p89336303411"></a><a name="p89336303411"></a>RestorePrerequisite</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p54481420516"><a name="p54481420516"></a><a name="p54481420516"></a>"RestorePrerequisite": {</p>
<p id="p194412142058"><a name="p194412142058"></a><a name="p194412142058"></a>"linux": {</p>
<p id="p8442141953"><a name="p8442141953"></a><a name="p8442141953"></a>"action": "tpops/gaussdb/tpops_gaussdb.py RestorePrerequisite",</p>
<p id="p134414141514"><a name="p134414141514"></a><a name="p134414141514"></a>"progress": "tpops/gaussdb/tpops_gaussdb.py RestorePrerequisiteProgress"</p>
<p id="p144214958"><a name="p144214958"></a><a name="p144214958"></a>}</p>
<p id="p12442014554"><a name="p12442014554"></a><a name="p12442014554"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p16933163015413"><a name="p16933163015413"></a><a name="p16933163015413"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p77611557519"><a name="p77611557519"></a><a name="p77611557519"></a>恢复前置任务, 主任务执行</p>
</td>
</tr>
</tbody>
</table>

```
def restore_pre_job(req_id, job_id, sub_id, data):
    """
    功能描述：恢复前置任务, 主任务执行, 检查参数是否符合要求, 配置roach映射关系
    参数：
     @req_id： 请求ID
     @job_id： 主任务任务ID
    返回值：
    """
    log.info(f'step 3: execute restore_pre_job,req_id:{req_id} job_id:{job_id}')
    # 1、验证参数
    param_inst = ResourceParam(req_id)
    param = param_inst.get_param()
    restore_inst = Restore(req_id, job_id, sub_id, data, param)
    cache_area = restore_inst.get_cache_path()
    result = True
    try:
        result, error_code = restore_inst.restore_pre_job()
    except Exception as err:
        log.info(f"restore pre job failed, err: {err}")
        result = False
    if result:
        result_file = os.path.join(cache_area, "RestorePrerequisiteProgress")
        pathlib.Path(result_file).touch()
    else:
        result_file = os.path.join(cache_area, "RestorePrerequisiteFailProgress")
        pathlib.Path(result_file).touch()
    # 2、配置roach映射关系
    # 3、检查region 是否一致
    log.info(f'step 3: finish to execute restore_pre_job,req_id:{req_id} job_id:{job_id}')
    return True
```

<a name="table518615518168"></a>
<table><thead align="left"><tr id="row3186125521620"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p1186155515160"><a name="p1186155515160"></a><a name="p1186155515160"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p171861955181619"><a name="p171861955181619"></a><a name="p171861955181619"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p101861255191616"><a name="p101861255191616"></a><a name="p101861255191616"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p81861559168"><a name="p81861559168"></a><a name="p81861559168"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1018655518168"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p4592315141715"><a name="p4592315141715"></a><a name="p4592315141715"></a>RestoreGenSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p12142115416172"><a name="p12142115416172"></a><a name="p12142115416172"></a>"RestoreGenSubJob": {</p>
<p id="p1614225412175"><a name="p1614225412175"></a><a name="p1614225412175"></a>"linux": {</p>
<p id="p14142125461717"><a name="p14142125461717"></a><a name="p14142125461717"></a>"action": "tpops/gaussdb/tpops_gaussdb.py RestoreGenSubJob",</p>
<p id="p214255451718"><a name="p214255451718"></a><a name="p214255451718"></a>"progress": ""</p>
<p id="p12142155461711"><a name="p12142155461711"></a><a name="p12142155461711"></a>}</p>
<p id="p1414265410171"><a name="p1414265410171"></a><a name="p1414265410171"></a>}</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p318611550161"><a name="p318611550161"></a><a name="p318611550161"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p1289120407191"><a name="p1289120407191"></a><a name="p1289120407191"></a>生成恢复所需要完成的子任务，如切换备份介质、指定备份工具、备份等等</p>
</td>
</tr>
</tbody>
</table>

```
def restore_gen_sub_job(req_id, job_id, sub_id, json):
    """
    功能描述：划分子任务
    参数：
    @req_id： 请求ID
    @job_id： 主任务任务ID
    @sub_id：子任务ID
    @json: 任务参数
    返回值：
    """
    log.info(
        f'start execute restore_gen_sub_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
    param_inst = ResourceParam(req_id)
    param = param_inst.get_param()
    restore_inst = Restore(req_id, job_id, sub_id, json, param)
    restore_inst.gen_sub_job()
    return True
```

<a name="table788013263289"></a>
<table><thead align="left"><tr id="row168811926172813"><th class="cellrowborder" valign="top" width="11.97%" id="mcps1.1.5.1.1"><p id="p13881102611282"><a name="p13881102611282"></a><a name="p13881102611282"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="24.09%" id="mcps1.1.5.1.2"><p id="p1188102610286"><a name="p1188102610286"></a><a name="p1188102610286"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="38.940000000000005%" id="mcps1.1.5.1.3"><p id="p1888119269287"><a name="p1888119269287"></a><a name="p1888119269287"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25%" id="mcps1.1.5.1.4"><p id="p98811926102815"><a name="p98811926102815"></a><a name="p98811926102815"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row788192618284"><td class="cellrowborder" valign="top" width="11.97%" headers="mcps1.1.5.1.1 "><p id="p04301412282"><a name="p04301412282"></a><a name="p04301412282"></a>Restore</p>
</td>
<td class="cellrowborder" valign="top" width="24.09%" headers="mcps1.1.5.1.2 "><p id="p687205832816"><a name="p687205832816"></a><a name="p687205832816"></a>"Restore": {</p>
<p id="p178735818281"><a name="p178735818281"></a><a name="p178735818281"></a>"linux": {</p>
<p id="p187358152814"><a name="p187358152814"></a><a name="p187358152814"></a>"action": "tpops/gaussdb/tpops_gaussdb.py Restore",</p>
<p id="p108765818281"><a name="p108765818281"></a><a name="p108765818281"></a>"progress": ""</p>
<p id="p14871158142811"><a name="p14871158142811"></a><a name="p14871158142811"></a>}</p>
<p id="p78718588284"><a name="p78718588284"></a><a name="p78718588284"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="38.940000000000005%" headers="mcps1.1.5.1.3 "><p id="p0881192619285"><a name="p0881192619285"></a><a name="p0881192619285"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25%" headers="mcps1.1.5.1.4 "><p id="p178811226142812"><a name="p178811226142812"></a><a name="p178811226142812"></a>恢复任务</p>
</td>
</tr>
</tbody>
</table>

```
def restore(req_id, job_id, sub_id, data):
    log.info(
        f'start restore, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
    output = ActionResult(code=ExecuteResultEnum.SUCCESS)
    EnvName.IAM_USERNAME = "job_targetEnv_auth_authKey"
    EnvName.IAM_PASSWORD = "job_targetEnv_auth_authPwd"
    param_inst = ResourceParam(req_id)
    param = param_inst.get_param()
    backup_inst = Restore(req_id, job_id, sub_id, data, param)
    result = backup_inst.restore_task()
    if not result:
        output.code = ExecuteResultEnum.INTERNAL_ERROR
    output_result_file(req_id, output.dict(by_alias=True))
    return ExecuteResultEnum.SUCCESS
```

<a name="table46911250103019"></a>
<table><thead align="left"><tr id="row11691195073012"><th class="cellrowborder" valign="top" width="14.87%" id="mcps1.1.5.1.1"><p id="p159725417329"><a name="p159725417329"></a><a name="p159725417329"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="47.25%" id="mcps1.1.5.1.2"><p id="p1797274119329"><a name="p1797274119329"></a><a name="p1797274119329"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="12.540000000000001%" id="mcps1.1.5.1.3"><p id="p109722417326"><a name="p109722417326"></a><a name="p109722417326"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="25.34%" id="mcps1.1.5.1.4"><p id="p8972144114327"><a name="p8972144114327"></a><a name="p8972144114327"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row3691950133012"><td class="cellrowborder" valign="top" width="14.87%" headers="mcps1.1.5.1.1 "><p id="p85571293312"><a name="p85571293312"></a><a name="p85571293312"></a>RestorePostJob</p>
</td>
<td class="cellrowborder" valign="top" width="47.25%" headers="mcps1.1.5.1.2 "><p id="p055398173213"><a name="p055398173213"></a><a name="p055398173213"></a>"RestorePostJob": {</p>
<p id="p755348133211"><a name="p755348133211"></a><a name="p755348133211"></a>"linux": {</p>
<p id="p8553158103212"><a name="p8553158103212"></a><a name="p8553158103212"></a>"action": "tpops/gaussdb/tpops_gaussdb.py RestorePostJob",</p>
<p id="p125531084323"><a name="p125531084323"></a><a name="p125531084323"></a>"progress": "tpops/gaussdb/tpops_gaussdb.py RestorePostJobProgress"</p>
<p id="p175531284327"><a name="p175531284327"></a><a name="p175531284327"></a>}</p>
<p id="p7553583329"><a name="p7553583329"></a><a name="p7553583329"></a>},</p>
</td>
<td class="cellrowborder" valign="top" width="12.540000000000001%" headers="mcps1.1.5.1.3 "><p id="p12591552113215"><a name="p12591552113215"></a><a name="p12591552113215"></a>\open-eBackup\src\AppPlugins\database\applications\conf</p>
</td>
<td class="cellrowborder" valign="top" width="25.34%" headers="mcps1.1.5.1.4 "><p id="p36912501301"><a name="p36912501301"></a><a name="p36912501301"></a>恢复后置任务</p>
</td>
</tr>
</tbody>
</table>

```
def restore_post_job(req_id, job_id, sub_id, data):
    """
    功能描述：恢复后置任务
    参数：
    @req_id： 请求ID
    @job_id： 主任务任务ID
    @sub_id：子任务ID
    返回值：
    """
    log.info(f"Start to execute the restore_post_job task.")
    output = ActionResult(code=ExecuteResultEnum.SUCCESS)
    try:
        body_param = tpops_parse_param_with_jsonschema(req_id)
    except Exception as err_code:
        raise Exception(f"Failed to parse job param file for {err_code}") from err_code
    if not body_param:
        raise Exception(f"Failed to parse job param file is none")
    restore_inst = Restore(req_id, job_id, sub_id, data, body_param)
    result = restore_inst.do_post()
    if not result:
        output.code = ExecuteResultEnum.INTERNAL_ERROR
    exec_overwrite_file(req_id, output.dict(by_alias=True))
    return True
```

### 5.2.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002408766638"></a>

python代码通过pycharm工具开发

### 5.2.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002408766650"></a>

由于数据库使用python开发，不涉及编译流程。

## 5.3. 虚拟化（范润州）<a name="ZH-CN_TOPIC_0000002442445773"></a>





### 5.3.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002442445761"></a>

![](figures/zh-cn_image_0000002442445813.png)

虚拟化插件各目录说明

<a name="table19792105115015"></a>
<table><thead align="left"><tr id="row10792454508"><th class="cellrowborder" valign="top" width="49.97%" id="mcps1.1.3.1.1"><p id="p1079214505012"><a name="p1079214505012"></a><a name="p1079214505012"></a>目录</p>
</th>
<th class="cellrowborder" valign="top" width="50.029999999999994%" id="mcps1.1.3.1.2"><p id="p147921659501"><a name="p147921659501"></a><a name="p147921659501"></a>说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row97925535011"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p12792145205015"><a name="p12792145205015"></a><a name="p12792145205015"></a>virtualization\src\common\cert_mgr</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p435719502290"><a name="p435719502290"></a><a name="p435719502290"></a>证书管理，一般不修改。</p>
</td>
</tr>
<tr id="row679312517501"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p18522081115"><a name="p18522081115"></a><a name="p18522081115"></a>virtualization\src\common\checkpoint</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p47938512505"><a name="p47938512505"></a><a name="p47938512505"></a>检查点目录文件管理，一般不修改。</p>
</td>
</tr>
<tr id="row1479312555017"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p0396173291316"><a name="p0396173291316"></a><a name="p0396173291316"></a>virtualization\src\common\client</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p77934510501"><a name="p77934510501"></a><a name="p77934510501"></a>RESTAPI客户端，一般不修改。</p>
</td>
</tr>
<tr id="row87936545017"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p15744154171311"><a name="p15744154171311"></a><a name="p15744154171311"></a>virtualization\src\common\execute_python</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p491829154515"><a name="p491829154515"></a><a name="p491829154515"></a>Python执行器，一般不修改。</p>
</td>
</tr>
<tr id="row1869313901"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p12693534016"><a name="p12693534016"></a><a name="p12693534016"></a>virtualization\src\common\client</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p1369317312018"><a name="p1369317312018"></a><a name="p1369317312018"></a>HTTP客户端，一般不修改。</p>
</td>
</tr>
<tr id="row385473306"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p55161238153"><a name="p55161238153"></a><a name="p55161238153"></a>virtualization\src\common\login_host</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p14854183308"><a name="p14854183308"></a><a name="p14854183308"></a>SSH客户端，一般不修改。</p>
</td>
</tr>
<tr id="row9811417017"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p1570343033020"><a name="p1570343033020"></a><a name="p1570343033020"></a>virtualization\src\common\model</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p1085412012"><a name="p1085412012"></a><a name="p1085412012"></a>请求体基类，一般不修改。</p>
</td>
</tr>
<tr id="row116284005"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p61621145015"><a name="p61621145015"></a><a name="p61621145015"></a>virtualization\src\common\openstorage_api_client</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p181629412013"><a name="p181629412013"></a><a name="p181629412013"></a>openstorage API 客户端，一般不修改。</p>
</td>
</tr>
<tr id="row430844402"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p173081741703"><a name="p173081741703"></a><a name="p173081741703"></a>virtualization\src\common\sha256</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p9308104306"><a name="p9308104306"></a><a name="p9308104306"></a>sha256计算工具，一般不修改。</p>
</td>
</tr>
<tr id="row544419415017"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p5444941500"><a name="p5444941500"></a><a name="p5444941500"></a>virtualization\src\common\token_mgr</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p184441541601"><a name="p184441541601"></a><a name="p184441541601"></a>令牌管理，一般不修改。</p>
</td>
</tr>
<tr id="row13696641201"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p179953481121"><a name="p179953481121"></a><a name="p179953481121"></a>virtualization\src\common\utils</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p1995104816219"><a name="p1995104816219"></a><a name="p1995104816219"></a>通用工具类，一般不修改。</p>
</td>
</tr>
<tr id="row9844041308"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p099518483214"><a name="p099518483214"></a><a name="p099518483214"></a>virtualization\src\common\uuid</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p1597816483210"><a name="p1597816483210"></a><a name="p1597816483210"></a>通用唯一标识符生成器，一般不修改</p>
</td>
</tr>
<tr id="row82215215220"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p182441657205211"><a name="p182441657205211"></a><a name="p182441657205211"></a>virtualization\src\job_controller\aio_datamover</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p124412579527"><a name="p124412579527"></a><a name="p124412579527"></a>异步数据迁移，一般不修改</p>
</td>
</tr>
<tr id="row1193811619718"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p112432573524"><a name="p112432573524"></a><a name="p112432573524"></a>virtualization\src\job_controller\factory</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p1724311575524"><a name="p1724311575524"></a><a name="p1724311575524"></a>任务工厂，生成不同的任务</p>
</td>
</tr>
<tr id="row1547015721210"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p2423162613812"><a name="p2423162613812"></a><a name="p2423162613812"></a>virtualization\src\job_controller\io_scheduler</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p469614419019"><a name="p469614419019"></a><a name="p469614419019"></a>io调度器。</p>
</td>
</tr>
<tr id="row136175718125"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p1984434306"><a name="p1984434306"></a><a name="p1984434306"></a>virtualization\src\job_controller\jobs</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p12844349019"><a name="p12844349019"></a><a name="p12844349019"></a>不同任务的处理流程，主要有备份、恢复、副本删除、即时挂载、副本校验。</p>
</td>
</tr>
<tr id="row71393814814"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p61391818486"><a name="p61391818486"></a><a name="p61391818486"></a>virtualization\src\job_controller\manager</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p161398854811"><a name="p161398854811"></a><a name="p161398854811"></a>任务管理器，主要用于终止任务</p>
</td>
</tr>
<tr id="row16168652195112"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p41688526518"><a name="p41688526518"></a><a name="p41688526518"></a>virtualization\src\protect_engines</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p131681352195115"><a name="p131681352195115"></a><a name="p131681352195115"></a>数据保护引擎，不同的应用对应一个专有的引擎</p>
</td>
</tr>
<tr id="row162711625115716"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p1631944115711"><a name="p1631944115711"></a><a name="p1631944115711"></a>virtualization\src\repository_handlers</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p12271825115720"><a name="p12271825115720"></a><a name="p12271825115720"></a>存储仓句柄类，目前有Meta仓，Cache仓，data仓</p>
</td>
</tr>
<tr id="row1921681585911"><td class="cellrowborder" valign="top" width="49.97%" headers="mcps1.1.3.1.1 "><p id="p621691575915"><a name="p621691575915"></a><a name="p621691575915"></a>virtualization\src\volume_handlers</p>
</td>
<td class="cellrowborder" valign="top" width="50.029999999999994%" headers="mcps1.1.3.1.2 "><p id="p7216141505918"><a name="p7216141505918"></a><a name="p7216141505918"></a>卷句柄类，不同的卷对应不同的操作句柄</p>
</td>
</tr>
</tbody>
</table>

### 5.3.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002408926490"></a>

虚拟化插件任务执行流程

<a name="table8400141319110"></a>
<table><thead align="left"><tr id="row84017139110"><th class="cellrowborder" valign="top" width="19.99%" id="mcps1.1.5.1.1"><p id="p3401213617"><a name="p3401213617"></a><a name="p3401213617"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="10.27%" id="mcps1.1.5.1.2"><p id="p184011613812"><a name="p184011613812"></a><a name="p184011613812"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="33.43%" id="mcps1.1.5.1.3"><p id="p040171313115"><a name="p040171313115"></a><a name="p040171313115"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="36.309999999999995%" id="mcps1.1.5.1.4"><p id="p64013131210"><a name="p64013131210"></a><a name="p64013131210"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row250812447297"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p395068122010"><a name="p395068122010"></a><a name="p395068122010"></a>PrerequisiteJob</p>
</td>
<td class="cellrowborder" valign="top" width="10.27%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="33.43%" headers="mcps1.1.5.1.3 "><p id="p13496940123416"><a name="p13496940123416"></a><a name="p13496940123416"></a>src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.h</p>
<p id="p119714503416"><a name="p119714503416"></a><a name="p119714503416"></a>src\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.h</p>
<p id="p8224194113513"><a name="p8224194113513"></a><a name="p8224194113513"></a>src\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.h</p>
<p id="p121110161354"><a name="p121110161354"></a><a name="p121110161354"></a>src\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.h</p>
<p id="p1948015288351"><a name="p1948015288351"></a><a name="p1948015288351"></a>src\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h</p>
</td>
<td class="cellrowborder" valign="top" width="36.309999999999995%" headers="mcps1.1.5.1.4 "><p id="p185081444132913"><a name="p185081444132913"></a><a name="p185081444132913"></a>执行前置任务，例如打快照等</p>
</td>
</tr>
<tr id="row893394718293"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p21414269209"><a name="p21414269209"></a><a name="p21414269209"></a>GenerateSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="10.27%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="33.43%" headers="mcps1.1.5.1.3 "><p id="p498520401355"><a name="p498520401355"></a><a name="p498520401355"></a>src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.h</p>
<p id="p09851740113511"><a name="p09851740113511"></a><a name="p09851740113511"></a>src\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.h</p>
<p id="p1098510402353"><a name="p1098510402353"></a><a name="p1098510402353"></a>src\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.h</p>
<p id="p7985104012356"><a name="p7985104012356"></a><a name="p7985104012356"></a>src\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.h</p>
<p id="p298564093513"><a name="p298564093513"></a><a name="p298564093513"></a>src\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h</p>
</td>
<td class="cellrowborder" valign="top" width="36.309999999999995%" headers="mcps1.1.5.1.4 "><p id="p693374710291"><a name="p693374710291"></a><a name="p693374710291"></a>生成子任务，每个卷对应一个子任务</p>
</td>
</tr>
<tr id="row36043893013"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p131637297203"><a name="p131637297203"></a><a name="p131637297203"></a>ExecuteSubJob</p>
</td>
<td class="cellrowborder" valign="top" width="10.27%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="33.43%" headers="mcps1.1.5.1.3 "><p id="p102151046113518"><a name="p102151046113518"></a><a name="p102151046113518"></a>src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.h</p>
<p id="p4215204614358"><a name="p4215204614358"></a><a name="p4215204614358"></a>src\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.h</p>
<p id="p1521584618353"><a name="p1521584618353"></a><a name="p1521584618353"></a>src\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.h</p>
<p id="p7215154614351"><a name="p7215154614351"></a><a name="p7215154614351"></a>src\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.h</p>
<p id="p13215246143517"><a name="p13215246143517"></a><a name="p13215246143517"></a>src\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h</p>
</td>
<td class="cellrowborder" valign="top" width="36.309999999999995%" headers="mcps1.1.5.1.4 "><p id="p96041383309"><a name="p96041383309"></a><a name="p96041383309"></a>执行子任务，进行备份</p>
</td>
</tr>
<tr id="row74837106307"><td class="cellrowborder" valign="top" width="19.99%" headers="mcps1.1.5.1.1 "><p id="p94044322204"><a name="p94044322204"></a><a name="p94044322204"></a>PostJob</p>
</td>
<td class="cellrowborder" valign="top" width="10.27%" headers="mcps1.1.5.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="33.43%" headers="mcps1.1.5.1.3 "><p id="p3131151183515"><a name="p3131151183515"></a><a name="p3131151183515"></a>src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.h</p>
<p id="p2013115163520"><a name="p2013115163520"></a><a name="p2013115163520"></a>src\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.h</p>
<p id="p14131951163518"><a name="p14131951163518"></a><a name="p14131951163518"></a>src\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.h</p>
<p id="p1313118518356"><a name="p1313118518356"></a><a name="p1313118518356"></a>src\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.h</p>
<p id="p413116511352"><a name="p413116511352"></a><a name="p413116511352"></a>src\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h</p>
</td>
<td class="cellrowborder" valign="top" width="36.309999999999995%" headers="mcps1.1.5.1.4 "><p id="p1448314102301"><a name="p1448314102301"></a><a name="p1448314102301"></a>执行后置任务，清理残留</p>
</td>
</tr>
</tbody>
</table>

任务流程会根据任务类型创建不同的应用引擎并调用相应的引擎接口

5.3.2.1 资源接入

<a name="table132051429616"></a>
<table><thead align="left"><tr id="row52055293116"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1920520299119"><a name="p1920520299119"></a><a name="p1920520299119"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p9205192911118"><a name="p9205192911118"></a><a name="p9205192911118"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1420532916115"><a name="p1420532916115"></a><a name="p1420532916115"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p152061629512"><a name="p152061629512"></a><a name="p152061629512"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p420614296112"><a name="p420614296112"></a><a name="p420614296112"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p72062297117"><a name="p72062297117"></a><a name="p72062297117"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row6206729714"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p820692912115"><a name="p820692912115"></a><a name="p820692912115"></a>ListApplicationResource</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p132060291719"><a name="p132060291719"></a><a name="p132060291719"></a>std::vector&lt;ApplicationResource&gt;&amp; returnValue</p>
<p id="p920642910114"><a name="p920642910114"></a><a name="p920642910114"></a>const ApplicationEnvironment&amp; appEnv</p>
<p id="p1020612294120"><a name="p1020612294120"></a><a name="p1020612294120"></a>const Application&amp; application</p>
<p id="p6206929915"><a name="p6206929915"></a><a name="p6206929915"></a>const ApplicationResource&amp; parentResource</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p820692910112"><a name="p820692910112"></a><a name="p820692910112"></a>returnValue：[OUT] 资源列表</p>
<p id="p120616291612"><a name="p120616291612"></a><a name="p120616291612"></a>appEnv：[IN] 受保护对象所在环境</p>
<p id="p120620291015"><a name="p120620291015"></a><a name="p120620291015"></a>application：[IN] 受保护对象信息</p>
<p id="p192061291916"><a name="p192061291916"></a><a name="p192061291916"></a>parentResource：[IN] 父资源信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p192061729616"><a name="p192061729616"></a><a name="p192061729616"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p14206729414"><a name="p14206729414"></a><a name="p14206729414"></a>资源扫描老版（同步，已停止使用）</p>
</td>
</tr>
</tbody>
</table>

```
void CNwareProtectEngine::ListApplicationResource(std::vector<ApplicationResource>& returnValue,
    const ApplicationEnvironment& appEnv, const Application& application, const ApplicationResource& parentResource)
{
    return;
}
```

<a name="table1316812283217"></a>
<table><thead align="left"><tr id="row1116820285219"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1216815287210"><a name="p1216815287210"></a><a name="p1216815287210"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p3169192812216"><a name="p3169192812216"></a><a name="p3169192812216"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p18169142819216"><a name="p18169142819216"></a><a name="p18169142819216"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p191691281528"><a name="p191691281528"></a><a name="p191691281528"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p91691928525"><a name="p91691928525"></a><a name="p91691928525"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1716992810212"><a name="p1716992810212"></a><a name="p1716992810212"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row17169172811210"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p16169162811219"><a name="p16169162811219"></a><a name="p16169162811219"></a>ListApplicationResourceV2</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p616942817216"><a name="p616942817216"></a><a name="p616942817216"></a>ResourceResultByPage &amp;page</p>
<p id="p81699286216"><a name="p81699286216"></a><a name="p81699286216"></a>const ListResourceRequest &amp;request</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p121695285217"><a name="p121695285217"></a><a name="p121695285217"></a>page：[OUT]分页结果</p>
<p id="p17169122810215"><a name="p17169122810215"></a><a name="p17169122810215"></a>request：[IN]资源扫描请求</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p18169112814220"><a name="p18169112814220"></a><a name="p18169112814220"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p181695285217"><a name="p181695285217"></a><a name="p181695285217"></a>资源扫描新版（异步）</p>
</td>
</tr>
</tbody>
</table>

```
void CNwareProtectEngine::ListApplicationResourceV2(ResourceResultByPage& page, const ListResourceRequest& request)
{
    SetAppEnv(request.appEnv);
    int64_t errorCode(0);
    if (!Init(false)) {
        ERRLOG("Init CNware engine failed! Subtype: %s", request.appEnv.subType.c_str());
        return;
    }
    std::string errorDes;
    if (!InitClient(errorCode, errorDes)) {
        ERRLOG("InitClient failed! Subtype: %s", request.appEnv.subType.c_str());
        return;
    }
    std::shared_ptr<CNwareResourceManager> ResourceMgrPtr = std::make_shared<CNwareResourceManager>(
        request.appEnv, request.condition, m_cnwareClient);
    if (ResourceMgrPtr == nullptr) {
        ERRLOG("Init ResourceMgrPtr failed! Subtype: %s", request.appEnv.subType.c_str());
        return;
    }
    CNwareRequest req;
    SetCommonInfo(req);
    if (ResourceMgrPtr->GetTargetResource(page, req) != SUCCESS) {
        ERRLOG("Get target resource failed! Subtype: %s", request.appEnv.subType.c_str());
        return;
    }
    return;
}
```

<a name="table64361271317"></a>
<table><thead align="left"><tr id="row18436192716312"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p9436727032"><a name="p9436727032"></a><a name="p9436727032"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p12436152714314"><a name="p12436152714314"></a><a name="p12436152714314"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p19436122717319"><a name="p19436122717319"></a><a name="p19436122717319"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p54362278312"><a name="p54362278312"></a><a name="p54362278312"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p114369272311"><a name="p114369272311"></a><a name="p114369272311"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p743617271232"><a name="p743617271232"></a><a name="p743617271232"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row54361327532"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1436627234"><a name="p1436627234"></a><a name="p1436627234"></a>DiscoverHostCluster</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p043622714310"><a name="p043622714310"></a><a name="p043622714310"></a>ApplicationEnvironment&amp; returnEnv</p>
<p id="p243632710310"><a name="p243632710310"></a><a name="p243632710310"></a>const ApplicationEnvironment&amp; appEnv</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p843672713312"><a name="p843672713312"></a><a name="p843672713312"></a>returnEnv：[OUT] 远程主机列表,不存在时应用程序列表为空</p>
<p id="p443632711317"><a name="p443632711317"></a><a name="p443632711317"></a>appEnv：[IN] 作为群集成员的应用程序环境信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p124366273313"><a name="p124366273313"></a><a name="p124366273313"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1543619271333"><a name="p1543619271333"></a><a name="p1543619271333"></a>查询主机集群信息</p>
</td>
</tr>
</tbody>
</table>

```
void CNwareProtectEngine::DiscoverHostCluster(ApplicationEnvironment& returnEnv,
    const ApplicationEnvironment& appEnv)
{
    return;
}
```

<a name="table165983527011"></a>
<table><thead align="left"><tr id="row13944592016"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p12281313415"><a name="p12281313415"></a><a name="p12281313415"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p132291513313"><a name="p132291513313"></a><a name="p132291513313"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p2022911132015"><a name="p2022911132015"></a><a name="p2022911132015"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p32297134119"><a name="p32297134119"></a><a name="p32297134119"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p722912138116"><a name="p722912138116"></a><a name="p722912138116"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p152290130116"><a name="p152290130116"></a><a name="p152290130116"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row9603652106"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p76038521501"><a name="p76038521501"></a><a name="p76038521501"></a>DiscoverAppCluster</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1960320521701"><a name="p1960320521701"></a><a name="p1960320521701"></a>ApplicationEnvironment&amp; returnEnv</p>
<p id="p186036525015"><a name="p186036525015"></a><a name="p186036525015"></a>const ApplicationEnvironment&amp; appEnv</p>
<p id="p2603452906"><a name="p2603452906"></a><a name="p2603452906"></a>const Application&amp; application</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p160445216010"><a name="p160445216010"></a><a name="p160445216010"></a>returnEnv：[OUT] 远程主机列表,不存在时应用程序列表为空</p>
<p id="p3604952300"><a name="p3604952300"></a><a name="p3604952300"></a>appEnv：[IN] 作为群集成员的应用程序环境信息</p>
<p id="p46042529016"><a name="p46042529016"></a><a name="p46042529016"></a>application：[IN] 应用信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p156049523010"><a name="p156049523010"></a><a name="p156049523010"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p96042529019"><a name="p96042529019"></a><a name="p96042529019"></a>查询应用集群信息</p>
</td>
</tr>
</tbody>
</table>

```
void CNwareProtectEngine::DiscoverAppCluster(ApplicationEnvironment& returnEnv,
    const ApplicationEnvironment& appEnv, const Application& application)
{
    SetAppEnv(appEnv);
    int64_t errorCode(FAILED);
    std::string errorDes;
    if (!Init(false)) {
        ERRLOG("Init CNware engine failed! Taskid: %s", appEnv.id.c_str());
        errorCode = INIT_CLIENT_FAILED;
        ThrowPluginException(errorCode);
    }
    if (m_cnwareClient == nullptr || m_cnwareClient->InitCNwareClient(m_appEnv) != SUCCESS) {
        ERRLOG("Build login body failed! Taskid: %s", m_appEnv.id.c_str());
        errorCode = INIT_CLIENT_FAILED;
        ThrowPluginException(errorCode);
    }
    CNwareRequest request;
    SetCommonInfo(request);
    RequestInfo requestInfo;
    m_cnwareClient->ForceLogOut(request);
    if (m_cnwareClient->GetSessionAndlogin(request, requestInfo, errorCode, errorDes) != SUCCESS) {
        ERRLOG("Login client failed! Taskid: %s", m_appEnv.id.c_str());
        ThrowPluginException(errorCode);
    }
    int32_t iret = m_cnwareClient->GetVersionInfo(request, returnEnv);
    if (iret != SUCCESS) {
        ERRLOG("DiscoverAppCluster failed! Taskid: %s", appEnv.id.c_str());
        errorDes = "Get CNware VersionInfo failed.";
        ThrowPluginException(errorCode, errorDes);
    }
    returnEnv.__set_id(appEnv.id);
    returnEnv.__set_name(appEnv.name);
    returnEnv.__set_type(appEnv.type);
    returnEnv.__set_subType(appEnv.subType);
    returnEnv.__set_endpoint(appEnv.endpoint);
    return;
}
```

<a name="table1228453413512"></a>
<table><thead align="left"><tr id="row72847341359"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p102845345513"><a name="p102845345513"></a><a name="p102845345513"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p72847346510"><a name="p72847346510"></a><a name="p72847346510"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1028433419519"><a name="p1028433419519"></a><a name="p1028433419519"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p6284934756"><a name="p6284934756"></a><a name="p6284934756"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p528423411514"><a name="p528423411514"></a><a name="p528423411514"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p162841434754"><a name="p162841434754"></a><a name="p162841434754"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row14284234156"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p158914431653"><a name="p158914431653"></a><a name="p158914431653"></a>DiscoverApplications</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p108994318517"><a name="p108994318517"></a><a name="p108994318517"></a>std::vector&lt;Application&gt;&amp; returnValue</p>
<p id="p178934314511"><a name="p178934314511"></a><a name="p178934314511"></a>const std::string&amp; appType</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p089154313511"><a name="p089154313511"></a><a name="p089154313511"></a>returnValue：[OUT]应用列表</p>
<p id="p489443156"><a name="p489443156"></a><a name="p489443156"></a>appType：[IN] 应用的类型</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p178912431353"><a name="p178912431353"></a><a name="p178912431353"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1989174318517"><a name="p1989174318517"></a><a name="p1989174318517"></a>应用发现</p>
</td>
</tr>
</tbody>
</table>

```
void CNwareProtectEngine::DiscoverApplications(std::vector<Application>& returnValue, const std::string& appType)
{
    return;
}
```

<a name="table16815653156"></a>
<table><thead align="left"><tr id="row2081511531052"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p10815155316515"><a name="p10815155316515"></a><a name="p10815155316515"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p081514538514"><a name="p081514538514"></a><a name="p081514538514"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1581517531516"><a name="p1581517531516"></a><a name="p1581517531516"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p881585311515"><a name="p881585311515"></a><a name="p881585311515"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p18152534512"><a name="p18152534512"></a><a name="p18152534512"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1381513531959"><a name="p1381513531959"></a><a name="p1381513531959"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row18151153156"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p08854595514"><a name="p08854595514"></a><a name="p08854595514"></a>CheckApplication</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p168856591055"><a name="p168856591055"></a><a name="p168856591055"></a>ActionResult&amp; returnValue</p>
<p id="p1088511594510"><a name="p1088511594510"></a><a name="p1088511594510"></a>const ApplicationEnvironment&amp; appEnv</p>
<p id="p128851859251"><a name="p128851859251"></a><a name="p128851859251"></a>const Application&amp; application</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p288525919512"><a name="p288525919512"></a><a name="p288525919512"></a>returnValue：[OUT] 0 成功，其他失败</p>
<p id="p6885859257"><a name="p6885859257"></a><a name="p6885859257"></a>appEnv：[IN] 受保护对象所在环境</p>
<p id="p1188525916511"><a name="p1188525916511"></a><a name="p1188525916511"></a>application：[IN] 受保护对象信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p3885459359"><a name="p3885459359"></a><a name="p3885459359"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p88851593513"><a name="p88851593513"></a><a name="p88851593513"></a>连通性校验</p>
</td>
</tr>
</tbody>
</table>

```
void CNwareProtectEngine::CheckApplication(ActionResult &returnValue, const ApplicationEnvironment &appEnv,
    const AppProtect::Application &application)
{
    INFOLOG("CheckApplication start! Task id:%s", m_jobId.c_str());
    SetAppEnv(appEnv);
    int64_t errorCode(0);
    std::vector<std::string> params {};
    if (!Init(false)) {
        ERRLOG("Init CNware engine failed! Taskid: %s", appEnv.id.c_str());
        errorCode = CNWARE_ERR_PARAM;
        params.emplace_back("");
        returnValue.__set_bodyErr(errorCode);
        returnValue.__set_bodyErrParams(params);
        returnValue.__set_code(ACTION_ERROR);
        return;
    }
    std::string errorDes;
    if (!AppInitClient(errorCode, errorDes)) {
        if (std::find(AUTH_FALED_CODE.begin(), AUTH_FALED_CODE.end(), errorCode) != AUTH_FALED_CODE.end()) {
            if (errorCode == UNAUTH_ERROR_CODE || errorCode == UNAUTH_LOCKED_CODE) {
                errorDes.erase(errorDes.size() - CN_COLOUM_LENTH);
            }
            params.emplace_back(errorDes);
            ERRLOG("Auth error, errorcode= %d, Des: %s! Taskid: %s", errorCode, errorDes.c_str(), m_jobId.c_str());
            returnValue.__set_bodyErr(CNWARE_AUTH_FAILED);
        } else if (errorCode == CERT_ERROR_CODE) {
            ERRLOG("Cert error, errorcode= %d, Des: %s! Taskid: %s", errorCode, errorDes.c_str(), m_jobId.c_str());
            returnValue.__set_bodyErr(CNWARE_CERT_FAILED);
            params.emplace_back("");
        } else {
            ERRLOG("InitClient failed, errorcode= %d, Des: %s! Taskid: %s",
                errorCode, errorDes.c_str(), m_jobId.c_str());
            returnValue.__set_bodyErr(CNWARE_CONNECT_FAILED);
            params.emplace_back("");
        }
        returnValue.__set_bodyErrParams(params);
        returnValue.__set_code(ACTION_ERROR);
        return;
    }
    INFOLOG("CheckApplication success! Task id:%s", m_jobId.c_str());
    params.emplace_back("");
    returnValue.__set_bodyErrParams(params);
    returnValue.__set_code(ACTION_SUCCESS);
    return;
}
```

5.3.2.2 备份

<a name="table33772443917"></a>
<table><thead align="left"><tr id="row1937784418919"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p53771447910"><a name="p53771447910"></a><a name="p53771447910"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p11377544099"><a name="p11377544099"></a><a name="p11377544099"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p33771844096"><a name="p33771844096"></a><a name="p33771844096"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p123774441397"><a name="p123774441397"></a><a name="p123774441397"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p1237704420915"><a name="p1237704420915"></a><a name="p1237704420915"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1537734419912"><a name="p1537734419912"></a><a name="p1537734419912"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row123779446913"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p937717441595"><a name="p937717441595"></a><a name="p937717441595"></a>AllowBackupInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p18378044292"><a name="p18378044292"></a><a name="p18378044292"></a>const AppProtect::BackupJob &amp;job</p>
<p id="p1378644193"><a name="p1378644193"></a><a name="p1378644193"></a>int32_t &amp;errorCode</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p193785445914"><a name="p193785445914"></a><a name="p193785445914"></a>job：[IN]主任务参数</p>
<p id="p337815441915"><a name="p337815441915"></a><a name="p337815441915"></a>errorCode：[OUT]错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p13781441596"><a name="p13781441596"></a><a name="p13781441596"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p637819441197"><a name="p637819441197"></a><a name="p637819441197"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1837834414914"><a name="p1837834414914"></a><a name="p1837834414914"></a>节点是否可执行当前备份任务</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::AllowBackupInLocalNode(const AppProtect::BackupJob &job, int32_t &errorCode)
{
    return CheckProtectEnvConn(job.protectEnv, job.protectObject.id, errorCode);
}
```

<a name="table165376401481"></a>
<table><thead align="left"><tr id="row1053844010811"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p753814407810"><a name="p753814407810"></a><a name="p753814407810"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p2053812401685"><a name="p2053812401685"></a><a name="p2053812401685"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1653812401985"><a name="p1653812401985"></a><a name="p1653812401985"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p17538340687"><a name="p17538340687"></a><a name="p17538340687"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p953816401288"><a name="p953816401288"></a><a name="p953816401288"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p13538154016817"><a name="p13538154016817"></a><a name="p13538154016817"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row175915251891"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p357103020919"><a name="p357103020919"></a><a name="p357103020919"></a>AllowBackupSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p10571301913"><a name="p10571301913"></a><a name="p10571301913"></a>const AppProtect::BackupJob&amp; job</p>
<p id="p17579301695"><a name="p17579301695"></a><a name="p17579301695"></a>const AppProtect::SubJob&amp; subJob int32_t &amp;errorCode</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p957030497"><a name="p957030497"></a><a name="p957030497"></a>job：[IN]主任务参数</p>
<p id="p1857113013910"><a name="p1857113013910"></a><a name="p1857113013910"></a>subJob：[IN]子任务参数</p>
<p id="p1757930197"><a name="p1757930197"></a><a name="p1757930197"></a>errorCode：[OUT]错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1557930497"><a name="p1557930497"></a><a name="p1557930497"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1557173017915"><a name="p1557173017915"></a><a name="p1557173017915"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1257133010917"><a name="p1257133010917"></a><a name="p1257133010917"></a>节点是否可执行当前备份子任务</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::AllowBackupSubJobInLocalNode(const AppProtect::BackupJob &job,
    const AppProtect::SubJob &subJob, int32_t &errorCode)
{
    if (CheckProtectEnvConn(job.protectEnv, job.protectObject.id, errorCode) != SUCCESS) {
        ERRLOG("Failed to check protect environment, taskId: %s", m_taskId.c_str());
        errorCode = CHECK_CNWARE_CONNECT_FAILED;
        CheckCertIsExist(errorCode);
        return FAILED;
    }
    if (subJob.jobName == REPORT_COPY_SUB_JOB) {
        return SUCCESS;
    }
    if (subJob.jobType == SubJobType::type::POST_SUB_JOB) {
        return SUCCESS;
    }
    BackupSubJobInfo backupSubJob {};
    if (!Module::JsonHelper::JsonStringToStruct(subJob.jobInfo, backupSubJob)) {
        ERRLOG("Get backup subjob info failed, %s", m_taskId.c_str());
        return FAILED;
    }
    int32_t erro;
    if (CheckStorageConnectionBackup(backupSubJob.m_volInfo, erro) != SUCCESS) {
        errorCode = CNWARE_STORAGEPOOL_NOTAVAILABLE_ERROR;
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table1364511182126"></a>
<table><thead align="left"><tr id="row1464591851213"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p364561861212"><a name="p364561861212"></a><a name="p364561861212"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p18645101814127"><a name="p18645101814127"></a><a name="p18645101814127"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p12645171831211"><a name="p12645171831211"></a><a name="p12645171831211"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p764518187123"><a name="p764518187123"></a><a name="p764518187123"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p15645201819127"><a name="p15645201819127"></a><a name="p15645201819127"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p364513185127"><a name="p364513185127"></a><a name="p364513185127"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2645618101213"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1847034416128"><a name="p1847034416128"></a><a name="p1847034416128"></a>CheckBackupJobType</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p10470164415120"><a name="p10470164415120"></a><a name="p10470164415120"></a>const JobTypeParam &amp;jobTypeParam</p>
<p id="p8470144416129"><a name="p8470144416129"></a><a name="p8470144416129"></a>bool &amp;checkRet</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p13470144171219"><a name="p13470144171219"></a><a name="p13470144171219"></a>jobTypeParam：[IN]任务参数，快照信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p14470184412123"><a name="p14470184412123"></a><a name="p14470184412123"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p0470134420120"><a name="p0470134420120"></a><a name="p0470134420120"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p64701644131213"><a name="p64701644131213"></a><a name="p64701644131213"></a>检查备份类型</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CheckBackupJobType(const JobTypeParam &jobTypeParam, bool &checkRet)
{
    if (ConnectToEnv(jobTypeParam.m_job.protectEnv) != SUCCESS) {
        ERRLOG("Failed to connect protect environment.");
        return FAILED;
    }
    if (!DoGetMachineMetadata(jobTypeParam.m_job.protectObject.id)) {
        ERRLOG("Set VM metadata info failed, %s", m_taskId.c_str());
        return FAILED;
    }
    if (m_vmInfo.m_volList.empty()) {
        ERRLOG("Fail to get vm volume list is empty.task id: %s", m_taskId.c_str());
        return FAILED;
    }
    if (jobTypeParam.m_snapshotInfo.m_volSnapList.size() < jobTypeParam.m_job.protectSubObject.size()) {
        WARNLOG("Number of protected volumes increased, convert to full backup.task id: %s",
            jobTypeParam.m_job.protectObject.id.c_str(), m_taskId.c_str());
        checkRet = false;
        return SUCCESS;
    }
    if (!CheckPreSnapShotValidity(jobTypeParam.m_job, jobTypeParam.m_snapshotInfo.m_volSnapList)) {
        WARNLOG("Check last snapshot info validity failed, convert to full backup.task id: %s",
            m_taskId.c_str());
        checkRet = false;
        return SUCCESS;
    }
    checkRet = true;
    return SUCCESS;
}
```

<a name="table3597125218719"></a>
<table><thead align="left"><tr id="row155973523718"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p175970521273"><a name="p175970521273"></a><a name="p175970521273"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p5597125212715"><a name="p5597125212715"></a><a name="p5597125212715"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p195971652779"><a name="p195971652779"></a><a name="p195971652779"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p459715219710"><a name="p459715219710"></a><a name="p459715219710"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p1359712521879"><a name="p1359712521879"></a><a name="p1359712521879"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p165978521473"><a name="p165978521473"></a><a name="p165978521473"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row185972529710"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1525340688"><a name="p1525340688"></a><a name="p1525340688"></a>CheckBeforeBackup</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p20253601188"><a name="p20253601188"></a><a name="p20253601188"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p62531701482"><a name="p62531701482"></a><a name="p62531701482"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p22531103812"><a name="p22531103812"></a><a name="p22531103812"></a>备份前检查</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CheckBeforeBackup()
{
    ApplicationLabelType hostCheckLabel;
    hostCheckLabel.label = CNWARE_BACKUP_CHECK_LABEL;
    hostCheckLabel.params = std::vector<std::string>{};
    ReportJobDetail(hostCheckLabel);
    std::string hostId;
    if (m_application.subType == "CNwareHost") {
        hostId = m_application.id;
    } else if (m_application.subType == "CNwareVm") {
        hostId = m_application.parentId;
    } else {
        hostId = "";
    }
    int32_t statusFlag {0};
    if (!CheckHostStatus(statusFlag, hostId)) {
        ERRLOG("Check host Status Failed, %s", m_taskId.c_str());
        hostCheckLabel.level = JobLogLevel::TASK_LOG_ERROR;
        hostCheckLabel.label = CNWARE_HOST_CHECK_FAILED_LABEL;
        hostCheckLabel.params = std::vector<std::string>{hostId, HOST_STATUS_MAP[statusFlag]};
        ReportJobDetail(hostCheckLabel);
        return FAILED;
    }
    if (!CheckVMStatus()) {
        ERRLOG("Check VM Status Failed, %s", m_taskId.c_str());
        return FAILED;
    }
    if (!CheckDisk()) {
        ERRLOG("Check disk type Failed, %s", m_taskId.c_str());
        return FAILED;
    }
    if (CheckResourceUsage(hostId) != SUCCESS) {
        ERRLOG("Check resouce usage Failed, %s", m_taskId.c_str());
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table1895612311515"></a>
<table><thead align="left"><tr id="row1995618381519"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p5956935151"><a name="p5956935151"></a><a name="p5956935151"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p2095613121518"><a name="p2095613121518"></a><a name="p2095613121518"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p14957337158"><a name="p14957337158"></a><a name="p14957337158"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p19571237153"><a name="p19571237153"></a><a name="p19571237153"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p995716319158"><a name="p995716319158"></a><a name="p995716319158"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p12957433156"><a name="p12957433156"></a><a name="p12957433156"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row139577318151"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p7780596159"><a name="p7780596159"></a><a name="p7780596159"></a>CreateSnapshot</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p578059181518"><a name="p578059181518"></a><a name="p578059181518"></a>SnapshotInfo&amp; snapshot</p>
<p id="p978079141517"><a name="p978079141517"></a><a name="p978079141517"></a>std::string&amp; errCode</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p1078015916155"><a name="p1078015916155"></a><a name="p1078015916155"></a>snapshot：[OUT]产生的快照信息</p>
<p id="p147804920156"><a name="p147804920156"></a><a name="p147804920156"></a>errCode: 错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p17808913156"><a name="p17808913156"></a><a name="p17808913156"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p167802917156"><a name="p167802917156"></a><a name="p167802917156"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p137804901514"><a name="p137804901514"></a><a name="p137804901514"></a>创建生产端快照</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CreateSnapshot(SnapshotInfo &snapshot, std::string &errCode)
{
    if (!DoGetMachineMetadata(m_backupPara->protectObject.id)) {
        ERRLOG("Set VM metadata info failed, %s", m_taskId.c_str());
        return FAILED;
    }
    if (m_vmInfo.m_volList.empty()) {
        ERRLOG("Failed, volume list is empty.task id: %s", m_taskId.c_str());
        return FAILED;
    }
    snapshot.m_moRef = Uuid::GenerateUuid();
    snapshot.m_vmMoRef = m_vmInfo.m_moRef;
    snapshot.m_vmName = m_vmInfo.m_name;
    DBGLOG("snapshot.m_moRef: %s, snapshot.m_vmMoRef: %s, snapshot.m_vmName: %s. %s", snapshot.m_moRef.c_str(),
        snapshot.m_vmMoRef.c_str(), snapshot.m_vmName.c_str(), m_taskId.c_str());
    CreateSnapshotRequest req;
    SetCommonInfo(req);
    req.SetDomainId(m_backupPara->protectObject.id);
    CustomDomainSnapshotReq reqCustom;
    if (m_backupPara->protectSubObject.size() != 0) {
        /* backup target volumes */
        FillTargetDisksToSnapshotMsg(reqCustom);
    }
    req.SetCustomDomainSnapshotReq(reqCustom);
    std::shared_ptr<CNwareResponse> response = m_cnwareClient->CreateSnapshot(req);
    if (response == nullptr || response->GetStatusCode() != static_cast<uint32_t>(Module::SC_OK)) {
        ERRLOG("Create volume snapshot failed, %s", m_taskId.c_str());
        return FAILED;
    } else {
        if (!GetSnapshotResult(response->GetTaskId(), snapshot, errCode)) {
            ERRLOG("Get snapshot result failed, %s", m_taskId.c_str());
            return FAILED;
        }
    }
    snapshot.m_snapFlag = response->GetTaskId();
    DealCephSnapshot(response->GetTaskId());
    return SUCCESS;
}
```

<a name="table597612341517"></a>
<table><thead align="left"><tr id="row1897762331517"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p397722314158"><a name="p397722314158"></a><a name="p397722314158"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1597752311510"><a name="p1597752311510"></a><a name="p1597752311510"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p7977202312152"><a name="p7977202312152"></a><a name="p7977202312152"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p179772232157"><a name="p179772232157"></a><a name="p179772232157"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p199772023191518"><a name="p199772023191518"></a><a name="p199772023191518"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p8977122310157"><a name="p8977122310157"></a><a name="p8977122310157"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row12977423111518"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p9821103718153"><a name="p9821103718153"></a><a name="p9821103718153"></a>DeleteSnapshot</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p18821183712151"><a name="p18821183712151"></a><a name="p18821183712151"></a>const SnapshotInfo&amp; snapshot</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p5821133781519"><a name="p5821133781519"></a><a name="p5821133781519"></a>snapshot：[IN]要删除的快照信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p17821103710159"><a name="p17821103710159"></a><a name="p17821103710159"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1982193717152"><a name="p1982193717152"></a><a name="p1982193717152"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p208211037171516"><a name="p208211037171516"></a><a name="p208211037171516"></a>刪除生产端快照</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::DeleteSnapshot(const SnapshotInfo &snapshot)
{
    InitRepoHandler();
    if (m_metaRepoHandler == nullptr) {
        ERRLOG("m_metaRepoHandler is nullptr, RepositoryHandler init failed.");
        return FAILED;
    }
    if (snapshot.m_volSnapList.empty()) {
        DBGLOG("Snapshot list is empty, no volume snapshot to be deleted, %s", m_taskId.c_str());
        return SUCCESS;
    }
    int32_t iRet = SUCCESS;
    if (DeleteCommonSnapshot(snapshot) != SUCCESS) {
        ERRLOG("Start Delete common snapshot failed, %s.", m_taskId.c_str());
        iRet = FAILED;
    }
    std::string snapshotCephInfo = m_metaRepoPath + VIRT_PLUGIN_CEPH_SNAPSHOT_INFO;
    std::string cephSnapFlag = "";
    if (m_metaRepoHandler->Exists(snapshotCephInfo)) {
        int res = Utils::RetryOpWithT<int>(std::bind(&Utils::ReadFile, m_metaRepoHandler, snapshotCephInfo,
            std::ref(cephSnapFlag)), SUCCESS, "ReadFile");
        if (res != SUCCESS) {
            ERRLOG("Failed to read file %s, %s", snapshotCephInfo.c_str(), m_taskId.c_str());
            return FAILED;
        }
    }
    if (!cephSnapFlag.empty() && DeleteCephSnapshot(cephSnapFlag) != SUCCESS) {
        ERRLOG("Delete ceph snapshot %s failed, %s", cephSnapFlag.c_str(), m_taskId.c_str());
        iRet = FAILED;
    }
    if (!snapshot.m_snapFlag.empty() && DeleteCephSnapshot(snapshot.m_snapFlag) != SUCCESS) {
        ERRLOG("Delete ceph snapshot %s failed, %s", snapshot.m_snapFlag.c_str(), m_taskId.c_str());
        iRet = FAILED;
    }
    INFOLOG("Delete snapshot & ceph(%s) finished, %s.", cephSnapFlag.c_str(), m_taskId.c_str());
    return iRet;
}
```

<a name="table1640149124312"></a>
<table><thead align="left"><tr id="row24119911437"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p641495431"><a name="p641495431"></a><a name="p641495431"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p15411097439"><a name="p15411097439"></a><a name="p15411097439"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p174120984311"><a name="p174120984311"></a><a name="p174120984311"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p18414914314"><a name="p18414914314"></a><a name="p18414914314"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p1441993435"><a name="p1441993435"></a><a name="p1441993435"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p641179104315"><a name="p641179104315"></a><a name="p641179104315"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2411297438"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p13242612194317"><a name="p13242612194317"></a><a name="p13242612194317"></a>QuerySnapshotExists</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p3242161215435"><a name="p3242161215435"></a><a name="p3242161215435"></a>SnapshotInfo&amp; snapshot</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p024221224319"><a name="p024221224319"></a><a name="p024221224319"></a>snapshot：[IN]要查询的快照</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p17242112124312"><a name="p17242112124312"></a><a name="p17242112124312"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p182421612184315"><a name="p182421612184315"></a><a name="p182421612184315"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p924314125432"><a name="p924314125432"></a><a name="p924314125432"></a>查询虚拟机快照</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::QuerySnapshotExists(SnapshotInfo &snapshot)
{
    if (snapshot.m_volSnapList.empty()) {
        ERRLOG("No snapshot provided to query, %s", m_taskId.c_str());
        return FAILED;
    }
    snapshot.m_deleted = true;
    CNwareDiskInfo volumeDetail;
    for (auto &volSnap : snapshot.m_volSnapList) {
        volumeDetail.m_id = "";
        if (!GetVolInfoOnStorage(volSnap.m_snapshotId, volumeDetail)) {
            ERRLOG("Get volume snapshot failed. Volume id: %s, snapshot id: %s. %s", volSnap.m_volUuid.c_str(),
                volSnap.m_snapshotId.c_str(), m_taskId.c_str());
            return FAILED;
        }
        if (volumeDetail.m_id != "") {
            snapshot.m_deleted = false;
        }
    }
    return SUCCESS;
}
```

<a name="table599616493188"></a>
<table><thead align="left"><tr id="row599634901812"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p189960491185"><a name="p189960491185"></a><a name="p189960491185"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p29966492181"><a name="p29966492181"></a><a name="p29966492181"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1399619497182"><a name="p1399619497182"></a><a name="p1399619497182"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p159965499184"><a name="p159965499184"></a><a name="p159965499184"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p12996184911818"><a name="p12996184911818"></a><a name="p12996184911818"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p49961249151820"><a name="p49961249151820"></a><a name="p49961249151820"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row799604911814"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p12643155761812"><a name="p12643155761812"></a><a name="p12643155761812"></a>GetMachineMetadata</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p46431657171811"><a name="p46431657171811"></a><a name="p46431657171811"></a>VMInfo&amp; vmInfo</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p86431857161813"><a name="p86431857161813"></a><a name="p86431857161813"></a>vmInfo：[OUT]虚拟机元数据信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p664316577189"><a name="p664316577189"></a><a name="p664316577189"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1664325721812"><a name="p1664325721812"></a><a name="p1664325721812"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p3643357191810"><a name="p3643357191810"></a><a name="p3643357191810"></a>获取虚拟机的元数据</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::GetMachineMetadata(VMInfo &vmInfo)
{
    std::string vmId;
    if (m_jobHandle->GetJobType() == JobType::BACKUP) {
        vmId = m_backupPara->protectObject.id;
    } else {
        vmId = m_restorePara->targetObject.id;
    }
    if (!DoGetMachineMetadata(vmId)) {
        ERRLOG("Get machine metadata failed, %s", m_taskId.c_str());
        return FAILED;
    }
    vmInfo = m_vmInfo;
    return SUCCESS;
}
```

<a name="table1366710538194"></a>
<table><thead align="left"><tr id="row1166745371917"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1566755319194"><a name="p1566755319194"></a><a name="p1566755319194"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p366714539196"><a name="p366714539196"></a><a name="p366714539196"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p8667105321911"><a name="p8667105321911"></a><a name="p8667105321911"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p56671153191919"><a name="p56671153191919"></a><a name="p56671153191919"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p36686538198"><a name="p36686538198"></a><a name="p36686538198"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p16681453151913"><a name="p16681453151913"></a><a name="p16681453151913"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1866875312192"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1384517602014"><a name="p1384517602014"></a><a name="p1384517602014"></a>GetVolumesMetadata</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1484517620204"><a name="p1484517620204"></a><a name="p1484517620204"></a>const VMInfo &amp;vmInfo                                       std::unordered_map&lt;std::string, std::string&gt;&amp; volsMetadata</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p10846186182016"><a name="p10846186182016"></a><a name="p10846186182016"></a>vmInfo：[IN]所属虚拟机的信息</p>
<p id="p784610622017"><a name="p784610622017"></a><a name="p784610622017"></a>volsMetadata：[OUT]卷的元数据信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p2846126112010"><a name="p2846126112010"></a><a name="p2846126112010"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p184656172013"><a name="p184656172013"></a><a name="p184656172013"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p108466672016"><a name="p108466672016"></a><a name="p108466672016"></a>获取卷的元数据（目前不在使用，虚拟机元数据已包含卷信息）</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::GetVolumesMetadata(const VMInfo &vmInfo,
    std::unordered_map<std::string, std::string> &volsMetadata)
{
    return SUCCESS;
}
```

<a name="table1875617274412"></a>
<table><thead align="left"><tr id="row207563218449"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p4756182104414"><a name="p4756182104414"></a><a name="p4756182104414"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1975616244416"><a name="p1975616244416"></a><a name="p1975616244416"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p147561427449"><a name="p147561427449"></a><a name="p147561427449"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p1975611254415"><a name="p1975611254415"></a><a name="p1975611254415"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p127561213448"><a name="p127561213448"></a><a name="p127561213448"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p11756624443"><a name="p11756624443"></a><a name="p11756624443"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2075642134417"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1775458444"><a name="p1775458444"></a><a name="p1775458444"></a>GetVolumeHandler</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p4775059442"><a name="p4775059442"></a><a name="p4775059442"></a>const VolInfo&amp; volInfo</p>
<p id="p27751851441"><a name="p27751851441"></a><a name="p27751851441"></a>std::shared_ptr&lt;VolumeHandler&gt;&amp;volHandler</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p67754544414"><a name="p67754544414"></a><a name="p67754544414"></a>volInfo：[IN]卷信息</p>
<p id="p17755574416"><a name="p17755574416"></a><a name="p17755574416"></a>volHandler：[OUT]卷处理句柄</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p147752584418"><a name="p147752584418"></a><a name="p147752584418"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p47754544413"><a name="p47754544413"></a><a name="p47754544413"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p47751554447"><a name="p47751554447"></a><a name="p47751554447"></a>获取卷的处理句柄</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::GetVolumeHandler(const VolInfo &volInfo, std::shared_ptr<VolumeHandler> &volHandler)
{
    std::shared_ptr<CNwareVolumeHandler> CNwareVolHandler =
        std::make_shared<CNwareVolumeHandler>(GetJobHandle(), volInfo, m_jobId, m_subJobId);
    if (CNwareVolHandler->InitializeVolumeInfo(CNWARE_CONF) != SUCCESS ||
        !CNwareVolHandler->InitClient()) {
        ERRLOG("Initialize volume info failed.");
        return FAILED;
    }
    volHandler = CNwareVolHandler;
    return SUCCESS;
}
```

<a name="table823410553440"></a>
<table><thead align="left"><tr id="row02356552447"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p9235155515441"><a name="p9235155515441"></a><a name="p9235155515441"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p2235855104413"><a name="p2235855104413"></a><a name="p2235855104413"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1523585511449"><a name="p1523585511449"></a><a name="p1523585511449"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p623515551442"><a name="p623515551442"></a><a name="p623515551442"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p023519556445"><a name="p023519556445"></a><a name="p023519556445"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p5235125520449"><a name="p5235125520449"></a><a name="p5235125520449"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row723511551449"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1392715824418"><a name="p1392715824418"></a><a name="p1392715824418"></a>GetSnapshotsOfVolume</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p18927135817440"><a name="p18927135817440"></a><a name="p18927135817440"></a>const VolInfo&amp; volInfo</p>
<p id="p2927185854414"><a name="p2927185854414"></a><a name="p2927185854414"></a>std::vector&lt;VolSnapInfo&gt;&amp; snapList</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p092775812446"><a name="p092775812446"></a><a name="p092775812446"></a>volInfo：[IN]卷信息</p>
<p id="p2927175819441"><a name="p2927175819441"></a><a name="p2927175819441"></a>snapList：[OUT]返回匹配的快照列表</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p199279587441"><a name="p199279587441"></a><a name="p199279587441"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p19927155818447"><a name="p19927155818447"></a><a name="p19927155818447"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p3928358204418"><a name="p3928358204418"></a><a name="p3928358204418"></a>获取指定卷之前创建的所有快照</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::GetSnapshotsOfVolume(const VolInfo &volInfo, std::vector<VolSnapInfo> &snapList)
{
    InitRepoHandler();
    if (m_metaRepoHandler == nullptr) {
        ERRLOG("m_metaRepoHandler is nullptr, RepositoryHandler init failed.");
        return FAILED;
    }
    std::string file = m_metaRepoPath + VIRT_PLUGIN_SNAPSHOT_INFO;
    if (!m_metaRepoHandler->Exists(file)) {
        INFOLOG("Snapshot.info file(%s) does not exist, %s", file.c_str(), m_taskId.c_str());
        return FAILED;
    }
    INFOLOG("Begin to query volume from file(%s).", file.c_str());
    SnapshotInfo tmpSnapInfo;
    if (Utils::LoadFileToStructWithRetry(m_metaRepoHandler, file, tmpSnapInfo) != SUCCESS) {
        ERRLOG("Load context failed, %s", m_taskId.c_str());
        return FAILED;
    }
    snapList = std::move(tmpSnapInfo.m_volSnapList);
    INFOLOG("snapList size(%d).", snapList.size());
    return SUCCESS;
}
```

5.3.2.3 恢复

<a name="table587618235249"></a>
<table><thead align="left"><tr id="row98771723142411"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p987732312244"><a name="p987732312244"></a><a name="p987732312244"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p8877122312413"><a name="p8877122312413"></a><a name="p8877122312413"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p48771523112411"><a name="p48771523112411"></a><a name="p48771523112411"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p1587742314245"><a name="p1587742314245"></a><a name="p1587742314245"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p787718232242"><a name="p787718232242"></a><a name="p787718232242"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p148771123102413"><a name="p148771123102413"></a><a name="p148771123102413"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row887716235246"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1116184631215"><a name="p1116184631215"></a><a name="p1116184631215"></a>AllowRestoreInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p125051521121613"><a name="p125051521121613"></a><a name="p125051521121613"></a>const AppProtect::RestoreJob &amp;job</p>
<p id="p111620468127"><a name="p111620468127"></a><a name="p111620468127"></a>int32_t &amp;errorCode</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p12922153201614"><a name="p12922153201614"></a><a name="p12922153201614"></a>job：[IN]主任务参数</p>
<p id="p18922534163"><a name="p18922534163"></a><a name="p18922534163"></a>errorCode：[OUT]错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p17596112153614"><a name="p17596112153614"></a><a name="p17596112153614"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p5800141121610"><a name="p5800141121610"></a><a name="p5800141121610"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p201171621111310"><a name="p201171621111310"></a><a name="p201171621111310"></a>节点是否可执行当前恢复任务</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::AllowRestoreInLocalNode(const RestoreJob &job, int32_t &errorCode)
{
    m_checkErrorCode = CNwareErrorCode::ALLOW_COMMON_ERROR;
    if (CheckProtectEnvConn(job.targetEnv, job.targetObject.id, errorCode) != SUCCESS) {
        ERRLOG("Failed to check protect environment, taskId: %s", m_taskId.c_str());
        errorCode = CHECK_CNWARE_CONNECT_FAILED;
        CheckCertIsExist(errorCode);
        return FAILED;
    }
    m_requestId = job.requestId;
    m_appEnv = job.targetEnv;
    m_application = job.targetObject;
    m_subObjects = job.restoreSubObjects;
    m_copy = job.copies[0];
    Json::Value jobAdvancePara;
    if (!Module::JsonHelper::JsonStringToJsonValue(job.extendInfo, jobAdvancePara)) {
        ERRLOG("Convert m_restorePara extendInfo failed, %s", m_jobId.c_str());
        return FAILED;
    }
    m_jobAdvPara = jobAdvancePara;
    if (jobAdvancePara.isMember("restoreLevel") && jobAdvancePara.isMember("targetLocation")) {
        m_restoreLevel = RestoreLevel(std::stoi(jobAdvancePara["restoreLevel"].asString()));
        m_targetLocation = jobAdvancePara["targetLocation"].asString();
    }
    if (CheckStoragePoolRestore(job.restoreSubObjects) != SUCCESS) {
        ERRLOG("CheckStoragePoolRestore failed, %s", m_taskId.c_str());
        errorCode = m_isSetArgs ? CNWARE_STORAGEPOOL_NOTAVAILABLE_ERROR : m_checkErrorCode;
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table54351550102415"></a>
<table><thead align="left"><tr id="row84351150132413"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p19435550152418"><a name="p19435550152418"></a><a name="p19435550152418"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1943585014247"><a name="p1943585014247"></a><a name="p1943585014247"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p843625032413"><a name="p843625032413"></a><a name="p843625032413"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p204361450192419"><a name="p204361450192419"></a><a name="p204361450192419"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p154361450142415"><a name="p154361450142415"></a><a name="p154361450142415"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p5436115018248"><a name="p5436115018248"></a><a name="p5436115018248"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row104361750172418"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p248316534242"><a name="p248316534242"></a><a name="p248316534242"></a>AllowRestoreSubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1248375322415"><a name="p1248375322415"></a><a name="p1248375322415"></a>const AppProtect::RestoreJob&amp; job</p>
<p id="p4483125382411"><a name="p4483125382411"></a><a name="p4483125382411"></a>const AppProtect::SubJob&amp; subJob int32_t &amp;errorCode</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p1748395319244"><a name="p1748395319244"></a><a name="p1748395319244"></a>job：[IN]主任务参数</p>
<p id="p44831953122420"><a name="p44831953122420"></a><a name="p44831953122420"></a>subJob：[IN]子任务参数</p>
<p id="p1748335315248"><a name="p1748335315248"></a><a name="p1748335315248"></a>errorCode：[OUT]错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1548314531247"><a name="p1548314531247"></a><a name="p1548314531247"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p19483153192411"><a name="p19483153192411"></a><a name="p19483153192411"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p648318537248"><a name="p648318537248"></a><a name="p648318537248"></a>节点是否可执行当前恢复子任务</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::AllowRestoreSubJobInLocalNode(const RestoreJob &job, const SubJob &subJob,
    int32_t &errorCode)
{
    if (CheckProtectEnvConn(job.targetEnv, job.targetObject.id, errorCode) != SUCCESS) {
        ERRLOG("Failed to check protect environment, taskId: %s", m_taskId.c_str());
        errorCode = CHECK_CNWARE_CONNECT_FAILED;
        CheckCertIsExist(errorCode);
        return FAILED;
    }
    if (subJob.jobType == SubJobType::type::POST_SUB_JOB) {
        return SUCCESS;
    }
    if (subJob.jobName == "PostSubJob") {
        return SUCCESS;
    }
    SubJobExtendInfo restoreSubJob {};
    if (!Module::JsonHelper::JsonStringToStruct(subJob.jobInfo, restoreSubJob)) {
        ERRLOG("Get backup subjob info failed, %s", m_taskId.c_str());
        return FAILED;
    }
    VolInfo targetVolumeInfo;
    if (!Module::JsonHelper::JsonStringToStruct(restoreSubJob.m_targetVolumeInfo, targetVolumeInfo)) {
        ERRLOG("Get backup subjob info failed, %s", m_taskId.c_str());
        return FAILED;
    }
    int32_t erro;
    if (CheckStorageConnectionBackup(targetVolumeInfo, erro) != SUCCESS) {
        errorCode = CNWARE_STORAGEPOOL_NOTAVAILABLE_ERROR;
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table207913072718"></a>
<table><thead align="left"><tr id="row4791607277"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p379160182717"><a name="p379160182717"></a><a name="p379160182717"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p197919002720"><a name="p197919002720"></a><a name="p197919002720"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p479409278"><a name="p479409278"></a><a name="p479409278"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p47950182716"><a name="p47950182716"></a><a name="p47950182716"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p177911062718"><a name="p177911062718"></a><a name="p177911062718"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p079130202719"><a name="p079130202719"></a><a name="p079130202719"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row17791107279"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p51573620275"><a name="p51573620275"></a><a name="p51573620275"></a>CheckBeforeRecover</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p415716132715"><a name="p415716132715"></a><a name="p415716132715"></a>const VMInfo&amp; vmObj</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p51575612273"><a name="p51575612273"></a><a name="p51575612273"></a>vmObj：副本虚拟机信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p171577615273"><a name="p171577615273"></a><a name="p171577615273"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p121571369275"><a name="p121571369275"></a><a name="p121571369275"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p215817652712"><a name="p215817652712"></a><a name="p215817652712"></a>恢复前检查</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CheckBeforeRecover(const VMInfo &vmObj)
{
    INFOLOG("Enter");
    if (m_restorePara == nullptr) {
        if (!InitJobPara()) {
            ERRLOG("InitJobPara, %s", m_taskId.c_str());
            return FAILED;
        }
    }
    ApplicationLabelType labelParam;
    labelParam.label = CNWARE_RESTORE_PRECHECK_LABEL;
    ReportJobDetail(labelParam);
    if (!CheckHostBeforeRecover(vmObj)) {
        ERRLOG("Check host before recover failed. %s", m_jobId.c_str());
        return FAILED;
    }
    std::string vmName;
    GetNewVMMachineName(vmName);
    if (!CheckVMNameValidity(vmName) || CheckVMNameUnique(vmName) != SUCCESS) {
        ERRLOG("Check vm name failed. %s", m_jobId.c_str());
        return FAILED;
    }
    if (!CheckVMStatus()) {
        ERRLOG("Check VM Status Failed, %s", m_taskId.c_str());
        return FAILED;
    }
    if (CheckStoragePoolRestore(m_restorePara->restoreSubObjects) != SUCCESS) {
        ERRLOG("Check storage pool failed.");
        ApplicationLabelType labelParam;
        labelParam.level = JobLogLevel::TASK_LOG_ERROR;
        labelParam.label = CNWARE_STORAGEPOOL_FAILED_LABEL;
        ReportJobDetail(labelParam);
        return FAILED;
    }
    INFOLOG("CheckBeforeRecover success.");
    return SUCCESS;
}
```

<a name="table1658185913020"></a>
<table><thead align="left"><tr id="row115805993010"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p658125903016"><a name="p658125903016"></a><a name="p658125903016"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p35855903018"><a name="p35855903018"></a><a name="p35855903018"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p8581759163010"><a name="p8581759163010"></a><a name="p8581759163010"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p658059173011"><a name="p658059173011"></a><a name="p658059173011"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p12591659143013"><a name="p12591659143013"></a><a name="p12591659143013"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p75915963015"><a name="p75915963015"></a><a name="p75915963015"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1459125917301"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p475418614318"><a name="p475418614318"></a><a name="p475418614318"></a>GenVolPair</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p4754106103117"><a name="p4754106103117"></a><a name="p4754106103117"></a>VMInfo &amp;vmObj</p>
<p id="p1075419693111"><a name="p1075419693111"></a><a name="p1075419693111"></a>const VolInfo &amp;copyVol</p>
<p id="p1875413673118"><a name="p1875413673118"></a><a name="p1875413673118"></a>const ApplicationResource &amp;targetVol</p>
<p id="p11754166183119"><a name="p11754166183119"></a><a name="p11754166183119"></a>VolMatchPairInfo &amp;volPairs</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p675416183112"><a name="p675416183112"></a><a name="p675416183112"></a>vmObj：[OUT]目标虚拟机对象</p>
<p id="p1075476143116"><a name="p1075476143116"></a><a name="p1075476143116"></a>copyVol：[IN]副本卷信息</p>
<p id="p137541615311"><a name="p137541615311"></a><a name="p137541615311"></a>targetVol：[IN]目标卷</p>
<p id="p97544623118"><a name="p97544623118"></a><a name="p97544623118"></a>volPairs：[OUT]卷匹配对，也做出参填充恢复目标卷信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p13754365314"><a name="p13754365314"></a><a name="p13754365314"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1675417620316"><a name="p1675417620316"></a><a name="p1675417620316"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p20754668311"><a name="p20754668311"></a><a name="p20754668311"></a>生成卷映射匹配对信息</p>
</td>
</tr>
</tbody>
</table>

```
int CNwareProtectEngine::GenVolPair(VMInfo &vmObj, const VolInfo &copyVol,
    const ApplicationResource &targetVol, VolMatchPairInfo &volPairs)
{
    InitRepoHandler();
    if (m_restoreLevel == RestoreLevel::RESTORE_TYPE_VM) {
        VolInfo dstVolInfo;
        Json::Value targetVolume;
        if (InitParaAndGetTargetVolume(targetVol, targetVolume) != SUCCESS) {
            ERRLOG("Get target volume info failed.");
            return FAILED;
        }
        DatastoreInfo storage;
        FormVolumeInfo(targetVolume, dstVolInfo, storage);
        if (CreateDiskByCopy(copyVol, dstVolInfo, storage) != SUCCESS) {
            ERRLOG("Create disk by copy failed.");
            return FAILED;
        }
        volPairs.AddVolPair(copyVol, dstVolInfo);
    } else {
        if (DoGenVolPairForDiskRestore(vmObj, copyVol, targetVol, volPairs) != SUCCESS) {
            ERRLOG("Generate volume pair for disk restore failed.");
            return FAILED;
        }
    }
    return SUCCESS;
}
```

<a name="table1967501313220"></a>
<table><thead align="left"><tr id="row7675131311323"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1267512134329"><a name="p1267512134329"></a><a name="p1267512134329"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p96751113163220"><a name="p96751113163220"></a><a name="p96751113163220"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p36751913163217"><a name="p36751913163217"></a><a name="p36751913163217"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p267518133328"><a name="p267518133328"></a><a name="p267518133328"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p7675113183218"><a name="p7675113183218"></a><a name="p7675113183218"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p116751913173220"><a name="p116751913173220"></a><a name="p116751913173220"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row367510133324"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1023019179328"><a name="p1023019179328"></a><a name="p1023019179328"></a>RenameMachine</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1230141763210"><a name="p1230141763210"></a><a name="p1230141763210"></a>const VMInfo &amp;vmInfo</p>
<p id="p152301017103216"><a name="p152301017103216"></a><a name="p152301017103216"></a>const std::string &amp;newName</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p42307178329"><a name="p42307178329"></a><a name="p42307178329"></a>vmInfo：[IN]虚拟机的信息</p>
<p id="p023071715328"><a name="p023071715328"></a><a name="p023071715328"></a>newName：[IN]新名称</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p19230917193217"><a name="p19230917193217"></a><a name="p19230917193217"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p132301117123211"><a name="p132301117123211"></a><a name="p132301117123211"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p3230017163213"><a name="p3230017163213"></a><a name="p3230017163213"></a>重命名虚拟机</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::RenameMachine(const VMInfo &vmInfo, const std::string &newName)
{
    if (newName.empty()) {
        WARNLOG("Empty name, exit. %s", m_jobId.c_str());
        return FAILED;
    }
    CNwareRequest req;
    SetCommonInfo(req);
    {
        Json::Value baseInfo;
        baseInfo["name"] = newName;
        Json::FastWriter writer;
        std::string bodyStr = writer.write(baseInfo);
        req.BuildBody(bodyStr);
    }
    std::shared_ptr<CNwareResponse> response = m_cnwareClient->ModifyBaseInfo(req, newName, vmInfo.m_uuid);
    if (response == nullptr) {
        ERRLOG("RenameMachine(%s) failed. %s", newName.c_str(), m_jobId.c_str());
        return FAILED;
    }
    if (!CheckTaskStatus(response->GetTaskId())) {
        ERRLOG("Query RenameMachine task status failed. %s", m_jobId.c_str());
        return FAILED;
    }
    INFOLOG("RenameMachine vm %s to %s success. %s", vmInfo.m_name.c_str(),
        newName.c_str(), m_jobId.c_str());
    return SUCCESS;
}
```

<a name="table1257353723220"></a>
<table><thead align="left"><tr id="row557393733219"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p9573113714326"><a name="p9573113714326"></a><a name="p9573113714326"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p18573143793215"><a name="p18573143793215"></a><a name="p18573143793215"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1457343717327"><a name="p1457343717327"></a><a name="p1457343717327"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p657353763217"><a name="p657353763217"></a><a name="p657353763217"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p17573137153214"><a name="p17573137153214"></a><a name="p17573137153214"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1157313377322"><a name="p1157313377322"></a><a name="p1157313377322"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row17573133783219"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p78609407322"><a name="p78609407322"></a><a name="p78609407322"></a>PowerOnMachine</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p386094043211"><a name="p386094043211"></a><a name="p386094043211"></a>const VMInfo &amp;vmInfo</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p178601340193217"><a name="p178601340193217"></a><a name="p178601340193217"></a>vmInfo：[IN]虚拟机的信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p138601440103213"><a name="p138601440103213"></a><a name="p138601440103213"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p188604407322"><a name="p188604407322"></a><a name="p188604407322"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p686034016321"><a name="p686034016321"></a><a name="p686034016321"></a>上电虚拟机</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::PowerOnMachine(const VMInfo &vmInfo)
{
    if (m_jobResult != AppProtect::JobResult::type::SUCCESS) {
        INFOLOG("Not to power on vm when job failed, %s", m_jobId.c_str());
        return SUCCESS;
    }
    m_reportParam.label = "";
    m_reportArgs = {};
    ApplicationLabelType labelParam;
    if (!vmInfo.m_name.empty()) {
        labelParam.label = CNWARE_POWERON_MACHINE_LABEL;
        labelParam.params = std::vector<std::string>{vmInfo.m_name};
        ReportJobDetail(labelParam);
    }
    if (DoPowerOnMachine(vmInfo) != SUCCESS) {
        labelParam.level = JobLogLevel::TASK_LOG_ERROR;
        labelParam.label = CNWARE_POWERON_MACHINE_FAILED_LABEL;
        labelParam.params = std::vector<std::string>{vmInfo.m_name};
        labelParam.errCode = CNWARE_POWEROFF_MACHINE_FAILED_ERROR;
        ReportJobDetail(labelParam);
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table18109135818326"></a>
<table><thead align="left"><tr id="row81092058103214"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p141096583327"><a name="p141096583327"></a><a name="p141096583327"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p41092589323"><a name="p41092589323"></a><a name="p41092589323"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p910995893214"><a name="p910995893214"></a><a name="p910995893214"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p10109558193212"><a name="p10109558193212"></a><a name="p10109558193212"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p4109358193214"><a name="p4109358193214"></a><a name="p4109358193214"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p201091958143219"><a name="p201091958143219"></a><a name="p201091958143219"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1010935823219"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p360716193319"><a name="p360716193319"></a><a name="p360716193319"></a>PowerOffMachine</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p060791193319"><a name="p060791193319"></a><a name="p060791193319"></a>const VMInfo &amp;vmInfo</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p1360710183315"><a name="p1360710183315"></a><a name="p1360710183315"></a>vmInfo：[IN]虚拟机的信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p136077118337"><a name="p136077118337"></a><a name="p136077118337"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p14607131153312"><a name="p14607131153312"></a><a name="p14607131153312"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p19607151143311"><a name="p19607151143311"></a><a name="p19607151143311"></a>下电虚拟机</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::PowerOffMachine(const VMInfo &vmInfo)
{
    if (m_restoreLevel == RestoreLevel::RESTORE_TYPE_VM) {
        return SUCCESS;
    }
    ApplicationLabelType labelParam;
    labelParam.label = CNwareErrorCode::CNWARE_POWEROFF_MACHINE_LABEL;
    labelParam.params = std::vector<std::string>{vmInfo.m_name};
    ReportJobDetail(labelParam);
    if (DoPowerOffMachine(vmInfo) != SUCCESS) {
        ERRLOG("DoPowerOffMachine failed. %s", m_taskId.c_str());
        labelParam.level = JobLogLevel::TASK_LOG_ERROR;
        labelParam.label = CNwareErrorCode::CNWARE_POWEROFF_MACHINE_FAILED_LABEL;
        labelParam.params = std::vector<std::string>{vmInfo.m_name};
        labelParam.errCode = CNwareErrorCode::CNWARE_POWERON_MACHINE_FAILED_ERROR;
        ReportJobDetail(labelParam);
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table12838806405"></a>
<table><thead align="left"><tr id="row128381606404"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p198387015409"><a name="p198387015409"></a><a name="p198387015409"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1683810184016"><a name="p1683810184016"></a><a name="p1683810184016"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p983800114013"><a name="p983800114013"></a><a name="p983800114013"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p19838608405"><a name="p19838608405"></a><a name="p19838608405"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p13838110104010"><a name="p13838110104010"></a><a name="p13838110104010"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1883913018403"><a name="p1883913018403"></a><a name="p1883913018403"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row48393024018"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1086110320405"><a name="p1086110320405"></a><a name="p1086110320405"></a>CreateMachine</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1986111310408"><a name="p1986111310408"></a><a name="p1986111310408"></a>VMInfo&amp; vmInfo</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p6861143184015"><a name="p6861143184015"></a><a name="p6861143184015"></a>vmInfo：[IN,OUT]入参包含要创建虚拟机的基本信息和卷元数据信息；出参包含创建的虚拟机的标识moref或uri</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p13861193194013"><a name="p13861193194013"></a><a name="p13861193194013"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1586213310402"><a name="p1586213310402"></a><a name="p1586213310402"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p178622374019"><a name="p178622374019"></a><a name="p178622374019"></a>创建虚拟机</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CreateMachine(VMInfo &vmInfo)
{
    INFOLOG("Enter");
    // 入参为副本虚拟机信息，将id置零，防止创建失败后，误删原虚拟机
    vmInfo.m_uuid = "";
    BuildNewVMRequest createVmReq;
    SetCommonInfo(createVmReq);
    AddDomainRequest addDomainInfo;
    if (FormatCreateMachineParam(vmInfo, addDomainInfo) != SUCCESS) {
        ERRLOG("Format create machine param failed.");
        return FAILED;
    }
    createVmReq.SetDomainInfo(addDomainInfo);
    std::string hostName;
    if (m_application.subType == "CNwareHost") {
        hostName = m_application.name;
    } else if (m_application.subType == "CNwareVm") {
        hostName = m_application.parentName;
    } else {
        ERRLOG("Format subType param error!");
        hostName = "";
    }
    ApplicationLabelType labelParam;
    labelParam.label = CNWARE_CREATE_MACHINE_LABEL;
    labelParam.params = std::vector<std::string>{hostName, addDomainInfo.mName};
    ReportJobDetail(labelParam);
    if (DoCreateMachine(vmInfo, addDomainInfo, createVmReq) != SUCCESS) {
        ERRLOG("DoCreateMachine failed. %s", m_taskId.c_str());
        labelParam.level = JobLogLevel::TASK_LOG_ERROR;
        labelParam.label = CNWARE_CREATE_MACHINE_FAILED_LABEL;
        labelParam.params = std::vector<std::string>{addDomainInfo.mHostId, addDomainInfo.mName};
        labelParam.errCode = CNWARE_CREATE_MACHINE_FAILED_ERROR;
        ReportJobDetail(labelParam);
        return FAILED;
    }
    if (ProcessBridgeInterface(vmInfo.m_uuid, vmInfo) != SUCCESS) {
        ERRLOG("Process BridgeInterface on vm(%s). %s", vmInfo.m_uuid.c_str(), m_taskId.c_str());
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table9509114112400"></a>
<table><thead align="left"><tr id="row6510184118401"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p151064112403"><a name="p151064112403"></a><a name="p151064112403"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p4510124114409"><a name="p4510124114409"></a><a name="p4510124114409"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p5510154111409"><a name="p5510154111409"></a><a name="p5510154111409"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p18510241114014"><a name="p18510241114014"></a><a name="p18510241114014"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p15104418402"><a name="p15104418402"></a><a name="p15104418402"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1151094116409"><a name="p1151094116409"></a><a name="p1151094116409"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2510144154017"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p161471444409"><a name="p161471444409"></a><a name="p161471444409"></a>DeleteMachine</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1147194444011"><a name="p1147194444011"></a><a name="p1147194444011"></a>const VMInfo&amp; vmInfo</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p9147104414408"><a name="p9147104414408"></a><a name="p9147104414408"></a>vmInfo：[IN]要删除的虚拟机的信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1614784494010"><a name="p1614784494010"></a><a name="p1614784494010"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p13147194434012"><a name="p13147194434012"></a><a name="p13147194434012"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p4147744164010"><a name="p4147744164010"></a><a name="p4147744164010"></a>删除虚拟机</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::DeleteMachine(const VMInfo &vmInfo)
{
    if (vmInfo.m_uuid.empty()) {
        DBGLOG("No need to delete VM.");
        return SUCCESS;
    }
    if (DoPowerOffMachine(vmInfo) != SUCCESS) {
        ERRLOG("PowerOffMachine(%s) before delete failed, %s", vmInfo.m_name.c_str(),
            m_taskId.c_str());
        return FAILED;
    }
    ApplicationLabelType labelParam;
    labelParam.params = std::vector<std::string>{vmInfo.m_locationName, vmInfo.m_name};
    labelParam.label = CNWARE_DELETE_MACHINE_LABEL;
    ReportJobDetail(labelParam);
    if (DoDeleteMachine(vmInfo) != SUCCESS) {
        labelParam.label = CNWARE_DELETE_MACHINE_FAILED_LABEL;
        labelParam.level = JobLogLevel::type::TASK_LOG_WARNING;
        ReportJobDetail(labelParam);
        return FAILED;
    }
    INFOLOG("Delete vm %s success. %s", vmInfo.m_name.c_str(), m_jobId.c_str());
    return SUCCESS;
}
```

<a name="table123203373333"></a>
<table><thead align="left"><tr id="row1320837123314"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p6321837143318"><a name="p6321837143318"></a><a name="p6321837143318"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1932183793316"><a name="p1932183793316"></a><a name="p1932183793316"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p83216373330"><a name="p83216373330"></a><a name="p83216373330"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p14321237113311"><a name="p14321237113311"></a><a name="p14321237113311"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p9321637153319"><a name="p9321637153319"></a><a name="p9321637153319"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p7321153720334"><a name="p7321153720334"></a><a name="p7321153720334"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row113219371338"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p746244073310"><a name="p746244073310"></a><a name="p746244073310"></a>DetachVolume</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p446211406334"><a name="p446211406334"></a><a name="p446211406334"></a>const VolInfo&amp; volObj</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p7462204093319"><a name="p7462204093319"></a><a name="p7462204093319"></a>volObj：[IN]卷信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p346214400331"><a name="p346214400331"></a><a name="p346214400331"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p18462640163314"><a name="p18462640163314"></a><a name="p18462640163314"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p17462140203316"><a name="p17462140203316"></a><a name="p17462140203316"></a>从生产存储卸载卷，用于卷挂载到备份客户端</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::DetachVolume(const VolInfo &volObj)
{
    INFOLOG("Enter");
    ApplicationLabelType labelParam;
    if (DoDetachVolume(volObj) != SUCCESS) {
        ERRLOG("DoDetachVolume failed. %s", m_jobId.c_str());
        labelParam.level = JobLogLevel::TASK_LOG_ERROR;
        labelParam.label = CNWARE_DETACH_VOLUME_FAILED_LABEL;
        labelParam.params = std::vector<std::string>{volObj.m_vmMoRef, volObj.m_name};
        labelParam.errCode = CNWARE_DETACH_VOLUME_FAILED_ERROR;
        labelParam.additionalDesc = std::vector<std::string>{ "Detach volume failed." };
        ReportJobDetail(labelParam);
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table1635462813419"></a>
<table><thead align="left"><tr id="row143541282417"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p7355182819417"><a name="p7355182819417"></a><a name="p7355182819417"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p19355102817412"><a name="p19355102817412"></a><a name="p19355102817412"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p173557286417"><a name="p173557286417"></a><a name="p173557286417"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p113551628174114"><a name="p113551628174114"></a><a name="p113551628174114"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p7355102813413"><a name="p7355102813413"></a><a name="p7355102813413"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p635532813419"><a name="p635532813419"></a><a name="p635532813419"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row3355142874119"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p9873203394112"><a name="p9873203394112"></a><a name="p9873203394112"></a>AttachVolume</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1387393310411"><a name="p1387393310411"></a><a name="p1387393310411"></a>const VolInfo&amp; volObj</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p208737335413"><a name="p208737335413"></a><a name="p208737335413"></a>volObj：[IN]卷信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p128731433114113"><a name="p128731433114113"></a><a name="p128731433114113"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p587363313418"><a name="p587363313418"></a><a name="p587363313418"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p987320335416"><a name="p987320335416"></a><a name="p987320335416"></a>挂载卷，将卷挂载到虚拟机</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::AttachVolume(const VolInfo &volObj)
{
    InitRepoHandler();
    std::string newVMMetaDataPath = m_cacheRepoPath + VirtPlugin::VIRT_PLUGIN_CACHE_ROOT + "new_vm.info";
    // 整机恢复，新建虚拟机不需要挂载磁盘到新虚拟机
    if (m_cacheRepoHandler->Exists(newVMMetaDataPath)) {
        INFOLOG("Create new vm, no need attach volume.");
        return SUCCESS;
    }
    std::string domainName = m_jobHandle->GetApp().name;
    ApplicationLabelType labelParam;
    labelParam.label = CNWARE_ATTACH_VOLUME_LABEL;
    labelParam.params = std::vector<std::string>{domainName, volObj.m_name};
    ReportJobDetail(labelParam);
    {
        std::lock_guard<std::mutex> lock(g_attachVolumeMutex);
        if (DoAttachVolume(volObj) != SUCCESS) {
            ERRLOG("DoAttachVolume failed. %s", m_taskId.c_str());
            labelParam.level = JobLogLevel::TASK_LOG_ERROR;
            labelParam.label = CNWARE_ATTACH_VOLUME_FAILED_LABEL;
            labelParam.params = std::vector<std::string>{domainName, volObj.m_name};
            labelParam.errCode = CNWARE_ATTACH_VOLUME_FAILED_ERROR;
            labelParam.additionalDesc = std::vector<std::string>{ "Attach volume failed." };
            ReportJobDetail(labelParam);
            return FAILED;
        }
    }
    return SUCCESS;
}
```

<a name="table27752587406"></a>
<table><thead align="left"><tr id="row207766588409"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p577665812405"><a name="p577665812405"></a><a name="p577665812405"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p17762581403"><a name="p17762581403"></a><a name="p17762581403"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p777605894012"><a name="p777605894012"></a><a name="p777605894012"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p77761858124012"><a name="p77761858124012"></a><a name="p77761858124012"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p5776258204015"><a name="p5776258204015"></a><a name="p5776258204015"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1477611582405"><a name="p1477611582405"></a><a name="p1477611582405"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row12776258164010"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p147688194112"><a name="p147688194112"></a><a name="p147688194112"></a>CreateVolume</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p676811117412"><a name="p676811117412"></a><a name="p676811117412"></a>const VolInfo &amp;volObj</p>
<p id="p1276818110415"><a name="p1276818110415"></a><a name="p1276818110415"></a>const std::string &amp;volMetaData</p>
<p id="p276814154113"><a name="p276814154113"></a><a name="p276814154113"></a>const std::string &amp;vmMoRef                               const DatastoreInfo &amp;dsInfo</p>
<p id="p127684120417"><a name="p127684120417"></a><a name="p127684120417"></a>VolInfo &amp;newVol</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p1776813124116"><a name="p1776813124116"></a><a name="p1776813124116"></a>volObj：待创卷的基本对象信息</p>
<p id="p127681817412"><a name="p127681817412"></a><a name="p127681817412"></a>volMetaData：待创卷的元数据信息</p>
<p id="p67686164111"><a name="p67686164111"></a><a name="p67686164111"></a>vmMoRef：卷所在的虚拟机moref</p>
<p id="p1776813184115"><a name="p1776813184115"></a><a name="p1776813184115"></a>dsInfo：数据存储信息</p>
<p id="p976817164116"><a name="p976817164116"></a><a name="p976817164116"></a>newVol：新创卷信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1576817184120"><a name="p1576817184120"></a><a name="p1576817184120"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p177681104118"><a name="p177681104118"></a><a name="p177681104118"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p07689110415"><a name="p07689110415"></a><a name="p07689110415"></a>创建卷，用于恢复时创建新卷</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CreateVolume(const VolInfo &backupVol, const std::string &volMetaData,
    const std::string &vmMoRef, const DatastoreInfo &storage, VolInfo &newVol)
{
    int ret = FAILED;
    ApplicationLabelType labelParam;
    labelParam.label = CNWARE_CREATE_VOLUME_LABEL;
    labelParam.params = std::vector<std::string>{newVol.m_name};
    ReportJobDetail(labelParam);
    std::vector<std::string> beforeDevList {};
    if (!ListDev(beforeDevList)) {
        ERRLOG("Get CreateVolume VolumeDev failed before.");
        return FAILED;
    }
    if (DoCreateVolume(backupVol, volMetaData, vmMoRef, storage, newVol) != SUCCESS) {
        ERRLOG("DoCreateVolume failed. %s", m_jobId.c_str());
        labelParam.level = JobLogLevel::TASK_LOG_ERROR;
        labelParam.label = CNWARE_CREATE_VOLUME_FAILED_LABEL;
        labelParam.params = std::vector<std::string>{newVol.m_name};
        labelParam.errCode = CNWARE_CREATE_VOLUME_FAILED_ERROR;
        labelParam.additionalDesc = std::vector<std::string>{ "Create volume failed." };
        ReportJobDetail(labelParam);
        return FAILED;
    }
    if (!GetNewAttachDev(beforeDevList)) {
        ERRLOG("Get CreateVolume VolumeDev failed after.");
        return FAILED;
    }
    INFOLOG("Create volume %s success, %s.", newVol.m_uuid.c_str(), m_taskId.c_str());
    return SUCCESS;
}
```

<a name="table1849018533411"></a>
<table><thead align="left"><tr id="row1449016537418"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1549055374118"><a name="p1549055374118"></a><a name="p1549055374118"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p14490195313416"><a name="p14490195313416"></a><a name="p14490195313416"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p10491853184120"><a name="p10491853184120"></a><a name="p10491853184120"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p12491453164120"><a name="p12491453164120"></a><a name="p12491453164120"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p12491105374119"><a name="p12491105374119"></a><a name="p12491105374119"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p5491553134120"><a name="p5491553134120"></a><a name="p5491553134120"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1549185310414"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p15741145674114"><a name="p15741145674114"></a><a name="p15741145674114"></a>DeleteVolume</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p67411256204118"><a name="p67411256204118"></a><a name="p67411256204118"></a>const VolInfo&amp; volObj</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p16741205612419"><a name="p16741205612419"></a><a name="p16741205612419"></a>volObj：[IN]卷信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p107411556194119"><a name="p107411556194119"></a><a name="p107411556194119"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p117411569417"><a name="p117411569417"></a><a name="p117411569417"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1741135612410"><a name="p1741135612410"></a><a name="p1741135612410"></a>删除卷，将卷从虚拟机上删除掉</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::DeleteVolume(const VolInfo &volObj)
{
    if (m_jobHandle->GetJobType() == JobType::RESTORE) {
        return SUCCESS;
    }
    return SUCCESS;
}
```

<a name="table6122894213"></a>
<table><thead align="left"><tr id="row612138174214"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p01310810428"><a name="p01310810428"></a><a name="p01310810428"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p31313814211"><a name="p31313814211"></a><a name="p31313814211"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p01388114214"><a name="p01388114214"></a><a name="p01388114214"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p18131813423"><a name="p18131813423"></a><a name="p18131813423"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p101310844212"><a name="p101310844212"></a><a name="p101310844212"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p131318894212"><a name="p131318894212"></a><a name="p131318894212"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1013981427"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p89561211144213"><a name="p89561211144213"></a><a name="p89561211144213"></a>ReplaceVolume</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p395611154210"><a name="p395611154210"></a><a name="p395611154210"></a>const VolInfo&amp; volObj</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p129561111144219"><a name="p129561111144219"></a><a name="p129561111144219"></a>volObj：[IN]卷信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p129561311114219"><a name="p129561311114219"></a><a name="p129561311114219"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p2956101110421"><a name="p2956101110421"></a><a name="p2956101110421"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p295661115426"><a name="p295661115426"></a><a name="p295661115426"></a>替换卷，将虚拟机上的卷替换成目标卷</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::ReplaceVolume(const VolInfo &volObj)
{
    return 0;
}
```

5.3.2.4 副本删除

<a name="table3449156463"></a>
<table><thead align="left"><tr id="row124491456467"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p164492554620"><a name="p164492554620"></a><a name="p164492554620"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p94494519469"><a name="p94494519469"></a><a name="p94494519469"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p3449195154610"><a name="p3449195154610"></a><a name="p3449195154610"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p2449256465"><a name="p2449256465"></a><a name="p2449256465"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p12449135114618"><a name="p12449135114618"></a><a name="p12449135114618"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p144493584619"><a name="p144493584619"></a><a name="p144493584619"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row194498514469"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1490110102461"><a name="p1490110102461"></a><a name="p1490110102461"></a>AllowDelCopyInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p7901171094612"><a name="p7901171094612"></a><a name="p7901171094612"></a>const AppProtect::DelCopyJob&amp; job</p>
<p id="p5901111014464"><a name="p5901111014464"></a><a name="p5901111014464"></a>ActionResult&amp; returnValue</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p990112108463"><a name="p990112108463"></a><a name="p990112108463"></a>job：[IN]主任务参数</p>
<p id="p1990191015465"><a name="p1990191015465"></a><a name="p1990191015465"></a>returnValue：[OUT]错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1690171054617"><a name="p1690171054617"></a><a name="p1690171054617"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p17901210194617"><a name="p17901210194617"></a><a name="p17901210194617"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p199012010104617"><a name="p199012010104617"></a><a name="p199012010104617"></a>节点是否可执行副本删除任务（有默认实现）</p>
</td>
</tr>
</tbody>
</table>

```
virtual int32_t AllowDelCopyInLocalNode(const AppProtect::DelCopyJob &job, ActionResult& returnValue)
    {
        return SUCCESS;
    }
```

<a name="table72112281466"></a>
<table><thead align="left"><tr id="row20211828134616"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p15211172819465"><a name="p15211172819465"></a><a name="p15211172819465"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1021192814615"><a name="p1021192814615"></a><a name="p1021192814615"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p421112814460"><a name="p421112814460"></a><a name="p421112814460"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p162115288464"><a name="p162115288464"></a><a name="p162115288464"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p19211428134613"><a name="p19211428134613"></a><a name="p19211428134613"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1321111281463"><a name="p1321111281463"></a><a name="p1321111281463"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row14211142813468"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p39928336468"><a name="p39928336468"></a><a name="p39928336468"></a>AllowDelCopySubJobInLocalNode</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p999243374612"><a name="p999243374612"></a><a name="p999243374612"></a>const AppProtect::DelCopyJob&amp; job</p>
<p id="p39921633104611"><a name="p39921633104611"></a><a name="p39921633104611"></a>const AppProtect::SubJob&amp; subJob</p>
<p id="p499293334610"><a name="p499293334610"></a><a name="p499293334610"></a>ActionResult&amp; returnValue</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p2992163374619"><a name="p2992163374619"></a><a name="p2992163374619"></a>job：[IN]主任务参数</p>
<p id="p19929337466"><a name="p19929337466"></a><a name="p19929337466"></a>subJob：[IN]子任务参数</p>
<p id="p149928331469"><a name="p149928331469"></a><a name="p149928331469"></a>returnValue：[OUT]错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p19992173324612"><a name="p19992173324612"></a><a name="p19992173324612"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1899223312469"><a name="p1899223312469"></a><a name="p1899223312469"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p999223312461"><a name="p999223312461"></a><a name="p999223312461"></a>节点是否可执行副本删除子任务（有默认实现）</p>
</td>
</tr>
</tbody>
</table>

```
virtual int32_t AllowDelCopySubJobInLocalNode(const AppProtect::DelCopyJob& job,
        const AppProtect::SubJob& subJob, ActionResult& returnValue)
    {
        return SUCCESS;
    }
```

5.3.2.5 即时挂载

<a name="table207816119484"></a>
<table><thead align="left"><tr id="row19781131113485"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1781131124813"><a name="p1781131124813"></a><a name="p1781131124813"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p6781201115481"><a name="p6781201115481"></a><a name="p6781201115481"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p9781171174812"><a name="p9781171174812"></a><a name="p9781171174812"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p2078131114482"><a name="p2078131114482"></a><a name="p2078131114482"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p27811111144818"><a name="p27811111144818"></a><a name="p27811111144818"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p678113116485"><a name="p678113116485"></a><a name="p678113116485"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1781161111482"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1674051754820"><a name="p1674051754820"></a><a name="p1674051754820"></a>CheckBeforeMount</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p18740101720481"><a name="p18740101720481"></a><a name="p18740101720481"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p16740201764811"><a name="p16740201764811"></a><a name="p16740201764811"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p9740171718488"><a name="p9740171718488"></a><a name="p9740171718488"></a>挂载前检查，检查虚拟机名称是否重复</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CheckBeforeMount()
{
    INFOLOG("Enter");
    int32_t statusFlag {0};
    std::string hostId {};
    if (m_application.subType == "CNwareHost") {
        hostId = m_application.id;
    } else if (m_application.subType == "CNwareVm") {
        hostId = m_application.parentId;
    } else {
        hostId = "";
    }
    if (!CheckHostStatus(statusFlag, hostId)) {
        ERRLOG("Check host Status Failed, %s", m_taskId.c_str());
        ApplicationLabelType hostCheckLabel;
        hostCheckLabel.level = JobLogLevel::TASK_LOG_ERROR;
        hostCheckLabel.label = CNwareErrorCode::CNWARE_HOST_CHECK_FAILED_LABEL;
        hostCheckLabel.params = std::vector<std::string>{hostId, HOST_STATUS_MAP[statusFlag]};
        ReportJobDetail(hostCheckLabel);
        return FAILED;
    }
    if (GetNewVMMachineInfo() != SUCCESS) {
        ERRLOG("GetNewVMMachineInfo vm name unique failed. %s", m_jobId.c_str());
        return FAILED;
    }
    if (!CheckVMNameValidity(m_config.m_name) || CheckVMNameUnique(m_config.m_name) != SUCCESS) {
        ERRLOG("Check vm name failed. %s", m_jobId.c_str());
        return FAILED;
    }
    if (GetIpStrForLivemount() != SUCCESS) {
        ERRLOG("Get IpStr For Livemount failed. %s", m_jobId.c_str());
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table9974173813495"></a>
<table><thead align="left"><tr id="row8974153810495"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p12974438204919"><a name="p12974438204919"></a><a name="p12974438204919"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p897483813494"><a name="p897483813494"></a><a name="p897483813494"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p7974438164918"><a name="p7974438164918"></a><a name="p7974438164918"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p1297413819497"><a name="p1297413819497"></a><a name="p1297413819497"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p197413818498"><a name="p197413818498"></a><a name="p197413818498"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p11974133819490"><a name="p11974133819490"></a><a name="p11974133819490"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row297420381494"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1329714501496"><a name="p1329714501496"></a><a name="p1329714501496"></a>CheckBeforeUnmount</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1829875019491"><a name="p1829875019491"></a><a name="p1829875019491"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p929817502497"><a name="p929817502497"></a><a name="p929817502497"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p13298105004919"><a name="p13298105004919"></a><a name="p13298105004919"></a>卸载前检查，检查虚拟机状态是否支持卸载</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CheckBeforeUnmount()
{
    return SUCCESS;
}
```

<a name="table869213304818"></a>
<table><thead align="left"><tr id="row569383320485"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p3693153304820"><a name="p3693153304820"></a><a name="p3693153304820"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p96931033154820"><a name="p96931033154820"></a><a name="p96931033154820"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p369318338483"><a name="p369318338483"></a><a name="p369318338483"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p1169315332483"><a name="p1169315332483"></a><a name="p1169315332483"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p5693833124813"><a name="p5693833124813"></a><a name="p5693833124813"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p106939337486"><a name="p106939337486"></a><a name="p106939337486"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row069313339488"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1384124620483"><a name="p1384124620483"></a><a name="p1384124620483"></a>CancelLiveMount</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p484134612484"><a name="p484134612484"></a><a name="p484134612484"></a>const VMInfo&amp; liveVm</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p188484617483"><a name="p188484617483"></a><a name="p188484617483"></a>liveVm：[IN]即时挂载元数据</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1384746164819"><a name="p1384746164819"></a><a name="p1384746164819"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p88444614482"><a name="p88444614482"></a><a name="p88444614482"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p88414614816"><a name="p88414614816"></a><a name="p88414614816"></a>取消即时挂载</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CancelLiveMount(const VMInfo &liveVm)
{
    std::string storeId = "";
    std::string storageId = "";
    if (!GetLiveMountStorageInfo(liveVm, storeId, storageId)) {
        ERRLOG("Get live mount storage info failed.");
        return FAILED;
    }
    // 移除临时存储
    if (!RemoveStorage(storageId)) {
        ERRLOG("Remove tmp storage failed.");
        return FAILED;
    }
    return SUCCESS;
}
```

<a name="table17767228497"></a>
<table><thead align="left"><tr id="row1176812264918"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p6768162184916"><a name="p6768162184916"></a><a name="p6768162184916"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p157681323494"><a name="p157681323494"></a><a name="p157681323494"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p176817244914"><a name="p176817244914"></a><a name="p176817244914"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p37689217494"><a name="p37689217494"></a><a name="p37689217494"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p07681212497"><a name="p07681212497"></a><a name="p07681212497"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p77681826495"><a name="p77681826495"></a><a name="p77681826495"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row47681215498"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p122171102491"><a name="p122171102491"></a><a name="p122171102491"></a>CreateLiveMount</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1421713104498"><a name="p1421713104498"></a><a name="p1421713104498"></a>const VMInfo&amp; copyVm</p>
<p id="p142171410144912"><a name="p142171410144912"></a><a name="p142171410144912"></a>VMInfo&amp; newVm</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p1721712101499"><a name="p1721712101499"></a><a name="p1721712101499"></a>copyVm：[IN]副本元数据</p>
<p id="p1021714106499"><a name="p1021714106499"></a><a name="p1021714106499"></a>newVm：[OUT]新创建即时挂载虚拟机元数据</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p172171310194910"><a name="p172171310194910"></a><a name="p172171310194910"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p121801084916"><a name="p121801084916"></a><a name="p121801084916"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1721814107497"><a name="p1721814107497"></a><a name="p1721814107497"></a>创建即时挂载</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareProtectEngine::CreateLiveMount(const VMInfo &copyVm, VMInfo &newVm)
{
    m_reportParam.label = "";
    m_reportArgs = std::vector<std::string>{};
    if (m_cnwareClient == nullptr || m_application.id.empty()) {
        ERRLOG("CreateLiveMount ptr nullptr. %s", m_jobId.c_str());
        return FAILED;
    }
    if (GetNewVMMachineInfo() != SUCCESS) {
        ERRLOG("Get new vm machine name failed.");
        return FAILED;
    }
    m_tempLiveName = CNWARE_LIVEMOUNT_PREFIX + m_jobId;
    std::string storeId;
    std::string storageId;
    if (PrepareStorage(storeId, storageId) != SUCCESS) {
        ERRLOG("Get new vm machine name failed.");
        return FAILED;
    }
    int32_t iRet = DoCreateLiveMount(copyVm, newVm, storeId, storageId);
    SaveLiveMountStorageInfo(newVm, storeId, storageId);
    return iRet;
}
```

5.3.2.6 通用接口

<a name="table2905531145015"></a>
<table><thead align="left"><tr id="row13906831125014"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p18906163195010"><a name="p18906163195010"></a><a name="p18906163195010"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p090615315503"><a name="p090615315503"></a><a name="p090615315503"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p15906113119504"><a name="p15906113119504"></a><a name="p15906113119504"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p129061631115015"><a name="p129061631115015"></a><a name="p129061631115015"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p1906331165018"><a name="p1906331165018"></a><a name="p1906331165018"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p290653118500"><a name="p290653118500"></a><a name="p290653118500"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row109061131175019"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p18931234105010"><a name="p18931234105010"></a><a name="p18931234105010"></a>PreHook</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p168931434105016"><a name="p168931434105016"></a><a name="p168931434105016"></a>const ExecHookParam&amp; para</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p1893143445014"><a name="p1893143445014"></a><a name="p1893143445014"></a>typedef struct ExecHookParam {</p>
<p id="p168931434175016"><a name="p168931434175016"></a><a name="p168931434175016"></a>HookType hookType{ HookType::PRE_HOOK };</p>
<p id="p11894163435015"><a name="p11894163435015"></a><a name="p11894163435015"></a>JobStage stage{ JobStage::PRE_PREREQUISITE };</p>
<p id="p9894334185018"><a name="p9894334185018"></a><a name="p9894334185018"></a>int nextState{0};</p>
<p id="p168941134145014"><a name="p168941134145014"></a><a name="p168941134145014"></a>int postHookState{0};</p>
<p id="p148941834165018"><a name="p148941834165018"></a><a name="p148941834165018"></a>int jobExecRet{Module::SUCCESS};</p>
<p id="p11894143410500"><a name="p11894143410500"></a><a name="p11894143410500"></a>} ExecHookParam;</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p198945345505"><a name="p198945345505"></a><a name="p198945345505"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1589414343502"><a name="p1589414343502"></a><a name="p1589414343502"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p689463425015"><a name="p689463425015"></a><a name="p689463425015"></a>任务的前置钩子，用于不同引擎的差异化处理</p>
</td>
</tr>
</tbody>
</table>

```
int CNwareProtectEngine::PreHook(const ExecHookParam &para)
{
    if (!InitJobPara()) {
        ERRLOG("InitJobPara, %s", m_taskId.c_str());
        return FAILED;
    }
    if (!InitLiveMountJobPara()) {
        ERRLOG("InitLiveMountJobPara, %s", m_taskId.c_str());
        return FAILED;
    }
    FinishLastTaskCache();
    if (para.stage == JobStage::EXECUTE_SUB_JOB) {
        m_reportParam = {
            "virtual_plugin_restore_job_execute_subjob_start_label",
            JobLogLevel::TASK_LOG_INFO,
            SubJobStatus::RUNNING, 0, 0 };
    }
    return SUCCESS;
}
```

<a name="table108961352115012"></a>
<table><thead align="left"><tr id="row2897752125010"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p16897115217508"><a name="p16897115217508"></a><a name="p16897115217508"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p289775255011"><a name="p289775255011"></a><a name="p289775255011"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p158971852205017"><a name="p158971852205017"></a><a name="p158971852205017"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p1789725235010"><a name="p1789725235010"></a><a name="p1789725235010"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p28977521500"><a name="p28977521500"></a><a name="p28977521500"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p489719527508"><a name="p489719527508"></a><a name="p489719527508"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row10897165245011"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p4203560506"><a name="p4203560506"></a><a name="p4203560506"></a>PostHook</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p122075620501"><a name="p122075620501"></a><a name="p122075620501"></a>const ExecHookParam&amp; para</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p152085611503"><a name="p152085611503"></a><a name="p152085611503"></a>typedef struct ExecHookParam {</p>
<p id="p420145616507"><a name="p420145616507"></a><a name="p420145616507"></a>HookType hookType{ HookType::PRE_HOOK };</p>
<p id="p18201756135014"><a name="p18201756135014"></a><a name="p18201756135014"></a>JobStage stage{ JobStage::PRE_PREREQUISITE };</p>
<p id="p320165612507"><a name="p320165612507"></a><a name="p320165612507"></a>int nextState{0};</p>
<p id="p1020105675013"><a name="p1020105675013"></a><a name="p1020105675013"></a>int postHookState{0};</p>
<p id="p02017562509"><a name="p02017562509"></a><a name="p02017562509"></a>int jobExecRet{Module::SUCCESS};</p>
<p id="p320856105013"><a name="p320856105013"></a><a name="p320856105013"></a>} ExecHookParam;</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p920205685015"><a name="p920205685015"></a><a name="p920205685015"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1220105617509"><a name="p1220105617509"></a><a name="p1220105617509"></a>src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p72025655016"><a name="p72025655016"></a><a name="p72025655016"></a>任务的后置钩子，用于不同引擎的差异化处理</p>
</td>
</tr>
</tbody>
</table>

```
int CNwareProtectEngine::PostHook(const ExecHookParam &para)
{
    if (para.stage != JobStage::POST_JOB) {
        return SUCCESS;
    }
    if (m_backupPara != nullptr) {
        if (HealthDomain(m_backupPara->protectObject.id) != SUCCESS) {
            ERRLOG("Health domain(%s) failed, %s", m_backupPara->protectObject.id.c_str(),
                m_taskId.c_str());
            return FAILED;
        }
    }
    if (m_restorePara != nullptr) {
        if (m_restoreLevel == RestoreLevel::RESTORE_TYPE_VM) {
            INFOLOG("Create new server, dont health vm status.");
            return SUCCESS;
        }
        if (HealthDomain(m_restorePara->targetObject.id) != SUCCESS) {
            ERRLOG("Health domain(%s) failed, %s", m_restorePara->targetObject.id.c_str(),
                m_taskId.c_str());
            return FAILED;
        }
    }
    return SUCCESS;
}
```

5.3.2.7 卷操作接口

<a name="table1191271155212"></a>
<table><thead align="left"><tr id="row19912811115214"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p0912811135212"><a name="p0912811135212"></a><a name="p0912811135212"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1791219113520"><a name="p1791219113520"></a><a name="p1791219113520"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1891261113529"><a name="p1891261113529"></a><a name="p1891261113529"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p59121611105215"><a name="p59121611105215"></a><a name="p59121611105215"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p11912111155212"><a name="p11912111155212"></a><a name="p11912111155212"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p291291112523"><a name="p291291112523"></a><a name="p291291112523"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1091291105212"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p9109121605220"><a name="p9109121605220"></a><a name="p9109121605220"></a>GetDirtyRanges</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p610914162523"><a name="p610914162523"></a><a name="p610914162523"></a>const VolSnapInfo &amp;preVolSnapshot</p>
<p id="p14110516145214"><a name="p14110516145214"></a><a name="p14110516145214"></a>const VolSnapInfo &amp;curVolSnapshot</p>
<p id="p1411021635219"><a name="p1411021635219"></a><a name="p1411021635219"></a>DirtyRanges &amp;dirtyRanges</p>
<p id="p10110101655211"><a name="p10110101655211"></a><a name="p10110101655211"></a>const uint64_t startOffset</p>
<p id="p8110916175217"><a name="p8110916175217"></a><a name="p8110916175217"></a>uint64_t &amp;endOffset</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p18110121617520"><a name="p18110121617520"></a><a name="p18110121617520"></a>preVolSnapshot：[IN]上一次CBT或快照</p>
<p id="p10110191610529"><a name="p10110191610529"></a><a name="p10110191610529"></a>curVolSnapshot：[IN]当前快照信息</p>
<p id="p16110161617525"><a name="p16110161617525"></a><a name="p16110161617525"></a>dirtyRanges：[IN,OUT]该卷的增量位置信息</p>
<p id="p18110121605216"><a name="p18110121605216"></a><a name="p18110121605216"></a>startOffset：[IN]块的起始位置</p>
<p id="p161101168522"><a name="p161101168522"></a><a name="p161101168522"></a>endOffset：[IN]块的结束位置</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p2110416135212"><a name="p2110416135212"></a><a name="p2110416135212"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p151101016185211"><a name="p151101016185211"></a><a name="p151101016185211"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p911014168528"><a name="p911014168528"></a><a name="p911014168528"></a>获取卷特定块的增量位置信息</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CloudVolumeHandler::GetDirtyRanges(const VolSnapInfo &preVolSnapshot, const VolSnapInfo &curVolSnapshot,
    DirtyRanges &dirtyRanges, const uint64_t startOffset, uint64_t &endOffset)
{
    dirtyRanges.UseFull();
    DirtyRange everything(startOffset, endOffset - startOffset);
    (void) dirtyRanges.AddRange(everything);
    return SUCCESS;
}
```

<a name="table1015618265529"></a>
<table><thead align="left"><tr id="row19156142685218"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p12157202635220"><a name="p12157202635220"></a><a name="p12157202635220"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p9157182655216"><a name="p9157182655216"></a><a name="p9157182655216"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p111572266520"><a name="p111572266520"></a><a name="p111572266520"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p615712655216"><a name="p615712655216"></a><a name="p615712655216"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p9157102635211"><a name="p9157102635211"></a><a name="p9157102635211"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p2157126125220"><a name="p2157126125220"></a><a name="p2157126125220"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row13157162635211"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p69595341525"><a name="p69595341525"></a><a name="p69595341525"></a>Open</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p695983435219"><a name="p695983435219"></a><a name="p695983435219"></a>const VolOpenMode&amp; mode</p>
<p id="p19959334165212"><a name="p19959334165212"></a><a name="p19959334165212"></a>const BackupSubJobInfo&amp; jobInfo</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p19959203425210"><a name="p19959203425210"></a><a name="p19959203425210"></a>mode：[IN]打开模式，只读或读写</p>
<p id="p8959153410525"><a name="p8959153410525"></a><a name="p8959153410525"></a>jobInfo：[IN]子任务对象信息</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p895917346526"><a name="p895917346526"></a><a name="p895917346526"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1295973465216"><a name="p1295973465216"></a><a name="p1295973465216"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p49591134175215"><a name="p49591134175215"></a><a name="p49591134175215"></a>打开卷，用于卷备份前的操作，如挂卷等</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareVolumeHandler::Open(const VolOpenMode &mode, const BackupSubJobInfo &jobInfo)
{
    if (!LoadCreatedSnapshotVolumeInfo(jobInfo, m_newCreateVolInfo)) {
        ERRLOG("Load snapshot info failed.");
        return FAILED;
    }
    if (!CheckAndAttachVolume()) {
        ERRLOG("CheckAndAttachVolume failed.");
        return FAILED;
    }
    if (!ChangeFilePriviledge(m_diskDevicePath, mode)) {
        ERRLOG("ChangeFilePriviledge failed. path: %s", m_diskDevicePath.c_str());
        return FAILED;
    }
    int32_t owMode = (mode == VolOpenMode::READ_WRITE) ? O_WRONLY : O_RDONLY;
    DISK_DEVICE_RETURN_CODE deviceCode = m_spDeviceFile->Open(m_diskDevicePath, owMode, m_volSizeInBytes);
    if (deviceCode != DISK_DEVICE_OK) {
        ERRLOG("Open disk device file[%s] failed.", m_diskDevicePath.c_str());
        return FAILED;
    }
    INFOLOG("Start to open disk for backup success.");
    return SUCCESS;
}
```

<a name="table184199516523"></a>
<table><thead align="left"><tr id="row2041925117529"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1141910513527"><a name="p1141910513527"></a><a name="p1141910513527"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1041955135212"><a name="p1041955135212"></a><a name="p1041955135212"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p241955195210"><a name="p241955195210"></a><a name="p241955195210"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p44197511529"><a name="p44197511529"></a><a name="p44197511529"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p7419251165214"><a name="p7419251165214"></a><a name="p7419251165214"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p13419155115218"><a name="p13419155115218"></a><a name="p13419155115218"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row2420195175214"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p11778185616524"><a name="p11778185616524"></a><a name="p11778185616524"></a>Open</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p477895610520"><a name="p477895610520"></a><a name="p477895610520"></a>const VolOpenMode&amp; mode</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p1577814565526"><a name="p1577814565526"></a><a name="p1577814565526"></a>mode：[IN]打开模式，只读或读写</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1777875665213"><a name="p1777875665213"></a><a name="p1777875665213"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1677818565520"><a name="p1677818565520"></a><a name="p1677818565520"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p16778556105210"><a name="p16778556105210"></a><a name="p16778556105210"></a>打开卷，用于卷恢复操作</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareVolumeHandler::Open(const VolOpenMode &mode)
{
    LOGGUARD("Enter");
    if (!CheckAndAttachVolume()) {
        ERRLOG("CheckAndAttachVolume failed.");
        return FAILED;
    }
    if (!ChangeFilePriviledge(m_diskDevicePath, mode)) {
        ERRLOG("ChangeFilePriviledge failed. path: %s", m_diskDevicePath.c_str());
        return FAILED;
    }
    int32_t owMode = (mode == VolOpenMode::READ_WRITE) ? O_WRONLY : O_RDONLY;
    DISK_DEVICE_RETURN_CODE deviceCode = m_spDeviceFile->Open(m_diskDevicePath, owMode, m_volSizeInBytes);
    if (deviceCode != DISK_DEVICE_OK) {
        ERRLOG("Open disk device file[%s] failed.", m_diskDevicePath.c_str());
        return FAILED;
    }
    INFOLOG("Start to open disk for backup success.");
    return SUCCESS;
}
```

<a name="table4691612195313"></a>
<table><thead align="left"><tr id="row10692121217536"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p169213129535"><a name="p169213129535"></a><a name="p169213129535"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p0692181220531"><a name="p0692181220531"></a><a name="p0692181220531"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1669241215310"><a name="p1669241215310"></a><a name="p1669241215310"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p6692111275315"><a name="p6692111275315"></a><a name="p6692111275315"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p126928122538"><a name="p126928122538"></a><a name="p126928122538"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p14692171215310"><a name="p14692171215310"></a><a name="p14692171215310"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1069211128538"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p195332015175312"><a name="p195332015175312"></a><a name="p195332015175312"></a>Close</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p12533315185317"><a name="p12533315185317"></a><a name="p12533315185317"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p12533171545313"><a name="p12533171545313"></a><a name="p12533171545313"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p175342153532"><a name="p175342153532"></a><a name="p175342153532"></a>关闭卷，用于卷备份后的操作，如卸卷等</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CNwareVolumeHandler::Close()
{
    if (m_spDeviceFile->Close() != DISK_DEVICE_OK) {
        std::string errorDes = m_spDeviceFile->GetErrString();
        ERRLOG("Close volume file failed, errorDes:%s", errorDes.c_str());
        return FAILED;
    }
    return CloudVolumeHandler::Close();
}
```

<a name="table67271943095"></a>
<table><thead align="left"><tr id="row197273431490"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p6727104320913"><a name="p6727104320913"></a><a name="p6727104320913"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p157276435918"><a name="p157276435918"></a><a name="p157276435918"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p5727114316914"><a name="p5727114316914"></a><a name="p5727114316914"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p6727184312912"><a name="p6727184312912"></a><a name="p6727184312912"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p127271043996"><a name="p127271043996"></a><a name="p127271043996"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p27276436914"><a name="p27276436914"></a><a name="p27276436914"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1672814310910"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p1037611491097"><a name="p1037611491097"></a><a name="p1037611491097"></a>ReadBlocks</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p123769491095"><a name="p123769491095"></a><a name="p123769491095"></a>const uint64_t &amp;offsetInBytes</p>
<p id="p83761149798"><a name="p83761149798"></a><a name="p83761149798"></a>uint64_t &amp;bufSizeInBytes                               std::shared_ptr&lt;uint8_t[]&gt; &amp;buf</p>
<p id="p637613497916"><a name="p637613497916"></a><a name="p637613497916"></a>std::shared_ptr&lt;uint8_t[]&gt; &amp;calBuffer                             std::shared_ptr&lt;uint8_t[]&gt; &amp;readBuffer</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p637674915915"><a name="p637674915915"></a><a name="p637674915915"></a>offsetInBytes：[IN]起始偏移</p>
<p id="p9376154912910"><a name="p9376154912910"></a><a name="p9376154912910"></a>bufSizeInBytes：[IN]要读的内容长度</p>
<p id="p17376149397"><a name="p17376149397"></a><a name="p17376149397"></a>buf：[OUT]读缓冲区</p>
<p id="p4376154913913"><a name="p4376154913913"></a><a name="p4376154913913"></a>calBuffer：[OUT]计算Hash缓冲区</p>
<p id="p2376174917914"><a name="p2376174917914"></a><a name="p2376174917914"></a>readBuffer：[OUT]读取Hash缓冲区</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p237613491893"><a name="p237613491893"></a><a name="p237613491893"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p53761249698"><a name="p53761249698"></a><a name="p53761249698"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1837694911918"><a name="p1837694911918"></a><a name="p1837694911918"></a>按位置读卷中的块</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CloudVolumeHandler::ReadBlocks(const uint64_t& offsetInBytes, uint64_t& bufferSizeInBytes,
    std::shared_ptr<uint8_t[]> &buffer, std::shared_ptr<uint8_t[]> &calBuffer, std::shared_ptr<uint8_t[]> &readBuffer)
{
    if (m_spDeviceFile->Read(offsetInBytes, bufferSizeInBytes, buffer) != DISK_DEVICE_OK) {
        ERRLOG("Read volume block failed, err desc:%s", m_spDeviceFile->GetErrString().c_str());
        return FAILED;
    }
    uint64_t readStartAddr = offsetInBytes / DEFAULT_BLOCK_SIZE * SHA256_DIGEST_LENGTH;
    if (m_backupType == AppProtect::BackupJobType::INCREMENT_BACKUP) {
        if (CalculateSha256::CalculateSha256Value(buffer, bufferSizeInBytes, calBuffer) != SUCCESS) {
            ERRLOG("Volume calculate hash data failed. start addr: %lld", offsetInBytes);
            return FAILED;
        }
        if (ReadHashData(readStartAddr, readBuffer)) {
            if (memcmp(readBuffer.get(), calBuffer.get(), SHA256_DIGEST_LENGTH) == 0) {
                return DATA_SAME_IGNORE_WRITE;
            }
        } else {
            WARNLOG("Read volume hash data failed, start addr: %llu, change the backuptype to full backup",
                readStartAddr);
            m_backupType = AppProtect::BackupJobType::FULL_BACKUP;
        }
        if (!UpdateHashValue(readStartAddr, calBuffer)) {
            ERRLOG("Failed to update hash value, start addr(%lld).", readStartAddr);
            return FAILED;
        }
    } else if (m_backupType == AppProtect::BackupJobType::FULL_BACKUP) {
        if (memcmp(buffer.get(), GetAllZeroDirtyRangeDataPtr().get(), DIRTY_RANGE_BLOCK_SIZE) == 0) {
            calBuffer = GetAllZeroDirtyRangeShaPtr();
            if (calBuffer == nullptr) {
                ERRLOG("Failed to get all zero dirty range sha ptr.");
                return FAILED;
            }
            if (!UpdateHashValue(readStartAddr, calBuffer)) {
                ERRLOG("Failed to update hash value, start addr(%lld).", readStartAddr);
                return FAILED;
            }
            return DATA_ALL_ZERO_IGNORE_WRITE;
        }
        if (CalculateSha256::CalculateSha256Value(buffer, bufferSizeInBytes, calBuffer) != SUCCESS) {
            ERRLOG("Volume calculate hash data failed. start addr: %lld", offsetInBytes);
            return FAILED;
        }
        if (!UpdateHashValue(readStartAddr, calBuffer)) {
            ERRLOG("Failed to update hash value, start addr(%lld).", readStartAddr);
            return FAILED;
        }
    }
    return SUCCESS;
}
```

<a name="table51991812201015"></a>
<table><thead align="left"><tr id="row320061221014"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1420031215103"><a name="p1420031215103"></a><a name="p1420031215103"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1220091210102"><a name="p1220091210102"></a><a name="p1220091210102"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p1320031251014"><a name="p1320031251014"></a><a name="p1320031251014"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p72001812141017"><a name="p72001812141017"></a><a name="p72001812141017"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p620041261012"><a name="p620041261012"></a><a name="p620041261012"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1220018124107"><a name="p1220018124107"></a><a name="p1220018124107"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1920081271015"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p16200121271016"><a name="p16200121271016"></a><a name="p16200121271016"></a>ReadBlocks</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p1820021211101"><a name="p1820021211101"></a><a name="p1820021211101"></a>const uint64_t &amp;offsetInBytes</p>
<p id="p8200161261020"><a name="p8200161261020"></a><a name="p8200161261020"></a>uint64_t &amp;bufSizeInBytes                               std::shared_ptr&lt;uint8_t[]&gt; &amp;buf</p>
<p id="p16200112111019"><a name="p16200112111019"></a><a name="p16200112111019"></a>std::shared_ptr&lt;uint8_t[]&gt; &amp;calBuffer                             std::shared_ptr&lt;uint8_t[]&gt; &amp;readBuffer</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p5200101281018"><a name="p5200101281018"></a><a name="p5200101281018"></a>offsetInBytes：[IN]起始偏移</p>
<p id="p82002012121018"><a name="p82002012121018"></a><a name="p82002012121018"></a>bufSizeInBytes：[IN]要读的内容长度</p>
<p id="p92001512141011"><a name="p92001512141011"></a><a name="p92001512141011"></a>buf：[OUT]读缓冲区</p>
<p id="p720131212104"><a name="p720131212104"></a><a name="p720131212104"></a>calBuffer：[OUT]计算Hash缓冲区</p>
<p id="p220131218105"><a name="p220131218105"></a><a name="p220131218105"></a>readBuffer：[OUT]读取Hash缓冲区</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p7201161271011"><a name="p7201161271011"></a><a name="p7201161271011"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p1620121211012"><a name="p1620121211012"></a><a name="p1620121211012"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p1820115127107"><a name="p1820115127107"></a><a name="p1820115127107"></a>按位置读卷中的块</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CloudVolumeHandler::WriteBlocks(const uint64_t& offsetInBytes, uint64_t& bufferSizeInBytes,
    std::shared_ptr<uint8_t[]> &buffer)
{
    if (m_spDeviceFile.get() == nullptr || buffer == nullptr) {
        ERRLOG("Disk device file is empty.");
        return Module::FAILED;
    }
    if (m_spDeviceFile->Write(offsetInBytes, bufferSizeInBytes, buffer) != DISK_DEVICE_OK) {
        ERRLOG("Write volume block failed, err desc:%s", m_spDeviceFile->GetErrString().c_str());
        return Module::FAILED;
    }
    int32_t ret = SUCCESS;
    TP_START("TP_WriteBlocks", 1, &ret);
    TP_END
    if (ret == FAILED) {
        return Module::FAILED;
    }
    return Module::SUCCESS;
}
```

<a name="table184681230151014"></a>
<table><thead align="left"><tr id="row1746873017103"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p16468830201020"><a name="p16468830201020"></a><a name="p16468830201020"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p18468730151012"><a name="p18468730151012"></a><a name="p18468730151012"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p174692302108"><a name="p174692302108"></a><a name="p174692302108"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p20469530161018"><a name="p20469530161018"></a><a name="p20469530161018"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p84691430171015"><a name="p84691430171015"></a><a name="p84691430171015"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p1846919304109"><a name="p1846919304109"></a><a name="p1846919304109"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row124691230101011"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p183171242191010"><a name="p183171242191010"></a><a name="p183171242191010"></a>GetVolumeSize</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p43171742121019"><a name="p43171742121019"></a><a name="p43171742121019"></a>卷大小</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p431711422102"><a name="p431711422102"></a><a name="p431711422102"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p11317442151014"><a name="p11317442151014"></a><a name="p11317442151014"></a>获取卷大小</p>
</td>
</tr>
</tbody>
</table>

```
uint64_t CloudVolumeHandler::GetVolumeSize()
{
    return m_volSizeInBytes;
}
```

<a name="table917555619102"></a>
<table><thead align="left"><tr id="row15176256131017"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p1917618562102"><a name="p1917618562102"></a><a name="p1917618562102"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1417615641017"><a name="p1417615641017"></a><a name="p1417615641017"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p13176105671011"><a name="p13176105671011"></a><a name="p13176105671011"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p017635601014"><a name="p017635601014"></a><a name="p017635601014"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p11176656101013"><a name="p11176656101013"></a><a name="p11176656101013"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p8176556111018"><a name="p8176556111018"></a><a name="p8176556111018"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row141761256191019"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p17304127141110"><a name="p17304127141110"></a><a name="p17304127141110"></a>TestDeviceConnection</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 "><p id="p15304177141115"><a name="p15304177141115"></a><a name="p15304177141115"></a>const std::string&amp; authExtendInfo</p>
<p id="p12304117141117"><a name="p12304117141117"></a><a name="p12304117141117"></a>int32_t&amp; erroCode</p>
</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 "><p id="p113045721118"><a name="p113045721118"></a><a name="p113045721118"></a>authExtendInfo：[IN]存储认证信息</p>
<p id="p930411712110"><a name="p930411712110"></a><a name="p930411712110"></a>erroCode：[OUT]错误码</p>
</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p18304147121114"><a name="p18304147121114"></a><a name="p18304147121114"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p143048791118"><a name="p143048791118"></a><a name="p143048791118"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p19304177101112"><a name="p19304177101112"></a><a name="p19304177101112"></a>检查卷对应生产存储连通性</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CloudVolumeHandler::TestDeviceConnection(const std::string &authExtendInfo, int32_t &erroCode)
{
    return SUCCESS;
}
```

<a name="table1879151310113"></a>
<table><thead align="left"><tr id="row1879131301117"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p107911213141110"><a name="p107911213141110"></a><a name="p107911213141110"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1679111341111"><a name="p1679111341111"></a><a name="p1679111341111"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p13791201311116"><a name="p13791201311116"></a><a name="p13791201311116"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p879117134111"><a name="p879117134111"></a><a name="p879117134111"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p1179221321117"><a name="p1179221321117"></a><a name="p1179221321117"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p197924132115"><a name="p197924132115"></a><a name="p197924132115"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1379211341111"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p105911417151112"><a name="p105911417151112"></a><a name="p105911417151112"></a>CleanLeftovers</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p6591181717115"><a name="p6591181717115"></a><a name="p6591181717115"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p185917171117"><a name="p185917171117"></a><a name="p185917171117"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p55914178119"><a name="p55914178119"></a><a name="p55914178119"></a>清理资源</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CloudVolumeHandler::CleanLeftovers()
{
    return SUCCESS;
}
```

<a name="table1087927181120"></a>
<table><thead align="left"><tr id="row15879277112"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p198722741113"><a name="p198722741113"></a><a name="p198722741113"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p1988127151111"><a name="p1988127151111"></a><a name="p1988127151111"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p198842712115"><a name="p198842712115"></a><a name="p198842712115"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p588127141113"><a name="p588127141113"></a><a name="p588127141113"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p148818275111"><a name="p148818275111"></a><a name="p148818275111"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p4881727191117"><a name="p4881727191117"></a><a name="p4881727191117"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row88862751113"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p2528134581116"><a name="p2528134581116"></a><a name="p2528134581116"></a>Flush</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p1052814455114"><a name="p1052814455114"></a><a name="p1052814455114"></a>0 成功，非0 失败</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p13529134514110"><a name="p13529134514110"></a><a name="p13529134514110"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p45291445151113"><a name="p45291445151113"></a><a name="p45291445151113"></a>刷新缓冲区</p>
</td>
</tr>
</tbody>
</table>

```
int32_t CloudVolumeHandler::Flush()
{
    return m_spDeviceFile->Flush() == DISK_DEVICE_OK ? Module::SUCCESS : Module::FAILED;
}
```

<a name="table1936115211114"></a>
<table><thead align="left"><tr id="row18936125214116"><th class="cellrowborder" valign="top" width="14.641464146414643%" id="mcps1.1.7.1.1"><p id="p3937135215117"><a name="p3937135215117"></a><a name="p3937135215117"></a>接口名称</p>
</th>
<th class="cellrowborder" valign="top" width="14.5014501450145%" id="mcps1.1.7.1.2"><p id="p393716525115"><a name="p393716525115"></a><a name="p393716525115"></a>参数</p>
</th>
<th class="cellrowborder" valign="top" width="26.762676267626762%" id="mcps1.1.7.1.3"><p id="p29375526116"><a name="p29375526116"></a><a name="p29375526116"></a>参数说明</p>
</th>
<th class="cellrowborder" valign="top" width="10.51105110511051%" id="mcps1.1.7.1.4"><p id="p793735211112"><a name="p793735211112"></a><a name="p793735211112"></a>返回值</p>
</th>
<th class="cellrowborder" valign="top" width="10.961096109610962%" id="mcps1.1.7.1.5"><p id="p149371852111115"><a name="p149371852111115"></a><a name="p149371852111115"></a>接口所在文件</p>
</th>
<th class="cellrowborder" valign="top" width="22.622262226222624%" id="mcps1.1.7.1.6"><p id="p8937145261117"><a name="p8937145261117"></a><a name="p8937145261117"></a>接口作用说明</p>
</th>
</tr>
</thead>
<tbody><tr id="row1493725221116"><td class="cellrowborder" valign="top" width="14.641464146414643%" headers="mcps1.1.7.1.1 "><p id="p17129165715118"><a name="p17129165715118"></a><a name="p17129165715118"></a>GetDiskDeviceFile</p>
</td>
<td class="cellrowborder" valign="top" width="14.5014501450145%" headers="mcps1.1.7.1.2 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="26.762676267626762%" headers="mcps1.1.7.1.3 ">&nbsp;&nbsp;</td>
<td class="cellrowborder" valign="top" width="10.51105110511051%" headers="mcps1.1.7.1.4 "><p id="p812925751115"><a name="p812925751115"></a><a name="p812925751115"></a>磁盘文件对象</p>
</td>
<td class="cellrowborder" valign="top" width="10.961096109610962%" headers="mcps1.1.7.1.5 "><p id="p18129165741119"><a name="p18129165741119"></a><a name="p18129165741119"></a>src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h</p>
</td>
<td class="cellrowborder" valign="top" width="22.622262226222624%" headers="mcps1.1.7.1.6 "><p id="p6129195771115"><a name="p6129195771115"></a><a name="p6129195771115"></a>获取磁盘文件对象</p>
</td>
</tr>
</tbody>
</table>

```
std::shared_ptr<DiskDeviceFile> GetDiskDeviceFile() override
    {
        return m_spDeviceFile;
    }
```

### 5.3.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002442445733"></a>

VSCode

CLion

### 5.3.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002408926458"></a>

1. 在protect\_engines目录增加新的引擎

2. 在目录下编写.cpp和.h文件

3. 在目录下编写对应的CMakeLists

![](figures/zh-cn_image_0000002442445781.png)

4. 将新加的引擎加入protect\_engines的CMakelists

![](figures/zh-cn_image_0000002442325845.png)

5. 将新引擎加入virtualization目录下的CMakeLists

![](figures/zh-cn_image_0000002408926506.png)

# 6. Demo开发指导<a name="ZH-CN_TOPIC_0000002442445769"></a>

此次demo开发代码均存放在open\_eBackup\_demo分支




## 6.1. 文件集Demo<a name="ZH-CN_TOPIC_0000002408926454"></a>




### 6.1.1. 界面插件Demo<a name="ZH-CN_TOPIC_0000002408766622"></a>

一、资源接入

1.  先后执行命令，创建组件和模块

    ng g m demo-fileset --routing

    ng g c demo-fileset --module=demo-fileset

2.  修改全局文件data-map.config.ts 在Resource\_Type、Application\_Type中增加类型

    ![](figures/zh-cn_image_0000002408926558.png)

    ![](figures/zh-cn_image_0000002408766718.png)

    protection.const.ts的ResourceType和ApplicationType中增加类型

    ![](figures/zh-cn_image_0000002442325901.png)

    ![](figures/zh-cn_image_0000002442325913.png)

    resource-catalogs.const.ts的RESOURCE\_CATALOGS 增加类型

    ![](figures/zh-cn_image_0000002442445829.png)

    permission.consts.ts 中新增保护路由和副本数据路由，然后将路由加到下方的URL\_PERMISSION中

    ![](figures/zh-cn_image_0000002442445877.png)

    ![](figures/zh-cn_image_0000002408766754.png)

    app-utils.service.ts在fileService中新增类型

    ![](figures/zh-cn_image_0000002408766706.png)

3.  修改app.component.ts和file-service-routing.module.ts

    ![](figures/zh-cn_image_0000002442445869.png)

    ![](figures/zh-cn_image_0000002442325925.png)

4.  demo-fileset组件中引入aui-database-template，配置configParams参数。

    html中使用aui-database-template组件

    ![](figures/zh-cn_image_0000002408766750.png)

    ts中定义config参数，传入activeIndex、tableCols、tableOpts

    ![](figures/zh-cn_image_0000002442325941.png)

    做完以上步骤，会看到如下界面

    ![](figures/zh-cn_image_0000002442325893.png)

5.  创建注册组件 ng g c demo-fileset-register --module，组件中声明formGroup使用liveUI中的lv-form创建表单，实现onOK函数，点击确认时框架会自动调用onOK函数实现下发接口功能。

    并将该组件引入到demo-fileset.component.ts，添加到config参数中的registerComponent。

    ![](figures/zh-cn_image_0000002408926590.png)

    注册组件需要实现两个功能，一个是创建表单收集用户填写的信息，一个是实现onOK函数调用service实现

    注册组件使用lv-form，传入formGroup，

    ![](figures/zh-cn_image_0000002442445885.png)

    在ts中使用FormBuilder创建表单，

    ![](figures/zh-cn_image_0000002442445845.png)

6.  接下来就是获取客户端，调用ClientManagerApiService.queryAgentListInfoUsingGET获取客户端，只需要传pluginType: \`\{资源类型\}Plugin\`。默认使用pageNo:0，pageSize:200参数查询。可以调用AppUtilsService中的getResourceByRecursion实现递归查询数据，

    ![](figures/zh-cn_image_0000002408926598.png)

7.  最后一步就是实现onOK函数

    注册资源只需要调用ProtectService.CreateResource接口，最简单版本的参数如下

    ![](figures/zh-cn_image_0000002408926570.png)

    通过以上步骤，简单的注册界面就弄好了，参数填写完毕后，点击注册按钮就可以下发接口

    ![](figures/zh-cn_image_0000002408766746.png)

    ![](figures/zh-cn_image_0000002442325917.png)

    以上是资源接入的流程，实际开发中还会有查询客户端、安全校验等复杂流程。

二、保护

1.  app-utils.service中定义好类型后，SLA创建界面会自动适配该应用，创建时使用的类型为appUtilsService中记录的slaId。

    ![](figures/zh-cn_image_0000002408766714.png)

    ![](figures/zh-cn_image_0000002442445873.png)

2.  sla.component.ts组件中增加FilesetDemo适配，这样注册完后sla列表就能正常展示

    ![](figures/zh-cn_image_0000002442445833.png)

    ![](figures/zh-cn_image_0000002408766702.png)

3.  select-sla组件中适配FileSetDemo类型，Common指的是金银铜，DemoFileset指的是上一步创建的SLA

    ![](figures/zh-cn_image_0000002442325889.png)

4.  这里需要检查database-template.component中getProtectType函数。该函数按照activeIndex返回类型，默认会返回ProtectResourceCategory.GeneralDB。

    ![](figures/zh-cn_image_0000002442325929.png)

    ProtectService会按照getProtectType返回的类型去protect-config中寻找对应的组件。默认使用ProtectResourceCategory.GeneralDB的配置，只支持选择SLA。

    ![](figures/zh-cn_image_0000002408766742.png)

    ProtectResourceCategory.GeneralDB不满足需求可以在protect-config.ts中适配FilesetDemo类型。

    ![](figures/zh-cn_image_0000002442325945.png)

5.  还有protect.service.ts需要修改，createProtect和modifyProtect需要按照应用分类执行对应的函数。

    ![](figures/zh-cn_image_0000002408926574.png)

6.  以上步骤做完后，会看到如下界面。

    ![](figures/zh-cn_image_0000002408926594.png)

7.  点击保护完成后，修改take-manual-bakcup.component组件，让Demo支持全量、增量、差异、日志备份

    ![](figures/zh-cn_image_0000002408926578.png)

8.  修改成功后手动备份展示如下，支持的策略就是上面写的全量、增量、差异和日志。

    ![](figures/zh-cn_image_0000002408926602.png)

三、恢复

1.  适配资源详情中的副本列表，修改resource-detail.service.ts，加入Demo类型

    ![](figures/zh-cn_image_0000002442325921.png)

    作用是点击资源名称时，会弹出资源详情抽屉，可以查看总览、副本数据以及任务

    ![](figures/zh-cn_image_0000002408926586.png)

2.  在app/business/explore/copy-data中新增copy-demo-fileset组件，

    ng g m copy-demo-fileset --routing

    ng g c copy-demo-file --module=copy-demo-fileset

    routing.module中默认匹配Demo组件

    ![](figures/zh-cn_image_0000002408926562.png)

3.  然后引入copy-file-service-routing.module.ts中

    ![](figures/zh-cn_image_0000002442325897.png)

    html中使用公用组件

    ![](figures/zh-cn_image_0000002442325909.png)

    ts中定义header和resourceType

    ![](figures/zh-cn_image_0000002442325937.png)

4.  备份完成后就能在数据利用里看到副本

    ![](figures/zh-cn_image_0000002442325933.png)

5.  在protection/host-app/demo-fileset中创建组件demo-fileset-restore，将其加入到restore.service.ts中

    ![](figures/zh-cn_image_0000002442445881.png)

    点击恢复功能可以看到DemoFilesetRestore已生效。

    ![](figures/zh-cn_image_0000002408926554.png)

6.  恢复组件中同样需要使用lv-form表单和实现restore函数，restore函数调用RestoreService.CreateRestoreTask就能下发恢复任务

    ![](figures/zh-cn_image_0000002408926582.png)

### 6.1.2. 控制面插件Demo<a name="ZH-CN_TOPIC_0000002442325837"></a>

1. 新增文件集插件应用时，首先需要新增SubTypeEnum，这里以新增FILESET\_DEMO为例。

1.1 在/REST\_API/src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/common/enums/resource\_enum.py文件中，classResourceSubTypeWithOrderEnum\(Enum\)类中新增以下代码:

```
FILESET_DEMO = ("FilesetDemo", 999)
```

class ResourceSubTypeEnum\(str, Enum\)类中新增以下代码：

```
FILESET_DEMO = "FilesetDemo"
```

1.2 在/REST\_API/src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-common/src/main/java/openbackup/system/base/sdk/resource/model/ResourceSubTypeEnum.java文件中，publicenumResourceSubTypeEnum类中新增以下代码：

```
 /**
  * 文件集插件demo
  */
 FILESET_DEMO(999,"FilesetDemo","FilesetDemo")
```

2.2 FILESET\_DEMO 主要逻辑实现在src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-plugins/pm-file-protection-plugins/pm-demo-protection-plugin/src/main/java/openbackup/demo/protection/access/provider/文件夹下，如图：

![](figures/zh-cn_image_0000002442445837.png)

2.1.1 DemoProvider.java文件是一个自定义资源提供者（ResourceProvider） 的实现类，用于在备份保护系统中管理“文件集Demo”类型的资源：

构造函数

![](figures/zh-cn_image_0000002408766734.png)

applicable函数：判断当前资源是否由本 Provider 处理

![](figures/zh-cn_image_0000002442445849.png)

beforeUpdate函数：在更新资源前检查是否存在该资源

![](figures/zh-cn_image_0000002442445857.png)

supplyDependency函数：返回是否能提供依赖项

![](figures/zh-cn_image_0000002408766730.png)

2.1.2 DemoAgentProvider.java文件是一个主机代理资源提供者（ResourceProvider） 的实现类，需要实现以下函数：

applicable：判断当前资源是否由本 Provider 处理

![](figures/zh-cn_image_0000002408766738.png)

supplyDependency：

![](figures/zh-cn_image_0000002408926566.png)

DemoCommonJobProvider.java在创建备份任务或挂载任务时，自动从资源里提取操作系统类型（OS Type），并注入到任务的扩展信息中，为后续流程做准备。需要实现以下函数：

applicable：判断当前资源是否由本 Provider 处理

![](figures/zh-cn_image_0000002442445861.png)

intercept:根据不同任务类型，在扩展信息中添加扩展操作系统

![](figures/zh-cn_image_0000002408766726.png)

2.1.1 DemoEnvironmentProvider.java文件主要用于主机环境资源与资源接入，需要实现以下函数：

scan：扫描当前主机所有资源

![](figures/zh-cn_image_0000002442445853.png)

applicable函数：判断当前资源是否由本 Provider 处理

![](figures/zh-cn_image_0000002408766710.png)

3. 新增高级保护参数，在/REST\_API/src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/protection/object/schemas/extends/params/fileset\_protection\_ext\_param.py文件中修改support\_value

![](figures/zh-cn_image_0000002442325905.png)

在src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-framework/pm-access-framework/pm-protection-access-framework/src/main/resources/config/application/agent-application.yaml新增以下类

![](figures/zh-cn_image_0000002442445865.png)

2.新增FILESET\_DEMO PM插件，在/REST\_API/src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-plugins/pm-file-protection-plugins目录下新增pm-demo-protection-plugin文件夹，如下图：

![](figures/zh-cn_image_0000002408766722.png)

2.1 在pm-demo-protection同级的pom.xml文件中新增以下构建依赖:

![](figures/zh-cn_image_0000002442445841.png)

2.2 在pm-demo-protection上层的pom.xml文件中新增以下构建依赖:

```
<modules>
    <module>pm-obs-protection-plugin</module>
    <module>pm-demo-protection-plugin</module>（新增）
</modules>
```

### 6.1.3. 文件插件Demo<a name="ZH-CN_TOPIC_0000002442325797"></a>

1. 在新增文件集插件应用时，首先需要新增备份和恢复需要使用的公共模块，这里以新增应用demo为例。

公共模块代码的存放位置为:

src/AppPlugins/file/src/common/demo

将新增demo的公共结构体放在DemoCommonStruct.h，将公共函数和流程的声明放在DemoCommonService.h，需要实现的函数放在DemoCommonService.cpp

![](figures/zh-cn_image_0000002408926510.png)

参考5.1.2章节中的介绍，新增一款Demo应用时需要实现以下接口

![](figures/zh-cn_image_0000002408766658.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>新增的类需要放在命名空间FilePlugin中，DemoComminService需要继承框架中的BasicJob。
>任务流程函数在这里声明为纯虚函数，在之后的backup和restore子类中进行实现。

2. 实现Demo的备份流程

![](figures/zh-cn_image_0000002408766654.png)

在src/AppPlugins/file/src/file\_service目录下创建demo\_backup

在DemoBackup类需要继承DemoCommonService类，同时对备份流程接口函数进行重写

![](figures/zh-cn_image_0000002408926514.png)

Demo中均实现了每个函数中日志的打印

![](figures/zh-cn_image_0000002408926502.png)![](figures/zh-cn_image_0000002442325853.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>每个函数退出之前需要对agent上报任务状态，否则agent收不到任务状态会导致agent和UBC认为任务未完成，不会下发下一个阶段的任务。
>同时在生成子任务的流程中需要生成一个子任务，否则子任务列表为空。在这种情况下，生成子任务函数后会agent会直接调用后置任务，不会调用执行子任务。

## 6.2. 数据库Demo<a name="ZH-CN_TOPIC_0000002442325801"></a>




### 6.2.1. 界面插件Demo<a name="ZH-CN_TOPIC_0000002408766626"></a>

数据库和文件集一样可以使用DatabaseTemplate组件快速搭建框架。

一、资源接入

1.  先后执行命令，创建组件和模块

    ng g m demo-db --routing

    ng g c demo-db --module=demo-db

2.  修改全局文件data-map.config.ts 在Resource\_Type、Application\_Type中增加类型

    ![](figures/zh-cn_image_0000002442325981.png)

    ![](figures/zh-cn_image_0000002442325949.png)

    protection.const.ts的ResourceType和ApplicationType中增加类型

    ![](figures/zh-cn_image_0000002408926622.png)

    ![](figures/zh-cn_image_0000002442445913.png)

    ![](figures/zh-cn_image_0000002442445921.png)

    resource-catalogs.const.ts的RESOURCE\_CATALOGS 增加类型

    ![](figures/zh-cn_image_0000002408766786.png)

    permission.const.ts 中新增保护路由和副本数据路由，然后将路由加到下方的URL\_PERMISSION中

    ![](figures/zh-cn_image_0000002408766790.png)

    ![](figures/zh-cn_image_0000002408926626.png)

    app-utils.service.ts在database中新增类型

    ![](figures/zh-cn_image_0000002442445929.png)

3.  修改app.component.ts和database-routing.module.ts

    ![](figures/zh-cn_image_0000002408766766.png)

    ![](figures/zh-cn_image_0000002408926606.png)

    ![](figures/zh-cn_image_0000002442325953.png)

4.  demo-db组件中引入aui-database-template，配置configParams参数。

    html中使用aui-database-template组件

    ![](figures/zh-cn_image_0000002408766778.png)

    ts中定义config参数，传入activeIndex、tableCols、tableOpts

    ![](figures/zh-cn_image_0000002442445909.png)

    做完以上步骤，会看到如下界面

    ![](figures/zh-cn_image_0000002442445889.png)

5.  创建注册组件 ng g c demo-db-register --module，组件中声明formGroup使用liveUI中的lv-form创建表单，实现onOK函数，点击确认时框架会自动调用onOK函数实现下发接口功能。

    并将该组件引入到demo-db.component.ts，添加到config参数中的registerComponent。

    ![](figures/zh-cn_image_0000002408766782.png)

    注册组件需要实现两个功能，一个是创建表单收集用户填写的信息，一个是实现onOK函数调用service实现

    注册组件使用lv-form，传入formGroup，

    ![](figures/zh-cn_image_0000002442325985.png)

    在ts中使用FormBuilder创建表单，

    ![](figures/zh-cn_image_0000002442325957.png)

6.  接下来就是获取客户端，调用ClientManagerApiService.queryAgentListInfoUsingGET获取客户端，只需要传pluginType: \`\{资源类型\}Plugin\`。默认使用pageNo:0，pageSize:200参数查询。可以调用AppUtilsService中的getResourceByRecursion实现递归查询数据，

    ![](figures/zh-cn_image_0000002445956849.png)

7.  最后一步就是实现onOK函数。注册资源需要调用下面的接口。

    ```
    ProtectedEnvironmentApiService.RegisterProtectedEnviroment
    ```

    ![](figures/zh-cn_image_0000002445917745.png)

    通过以上步骤，简单的注册界面就弄好了，参数填写完毕后，点击注册按钮就可以下发接口

    ![](figures/zh-cn_image_0000002442325961.png)

    ![](figures/zh-cn_image_0000002442325989.png)

    以上是资源接入的流程，实际开发中还会有查询客户端、安全校验等复杂流程。

二、保护

1.  app-utils.service中定义好类型后，SLA创建界面会自动适配该应用，创建时使用的类型为appUtilsService中记录的slaId。

    ![](figures/zh-cn_image_0000002408926630.png)

    ![](figures/zh-cn_image_0000002408766758.png)

2.  sla.component.ts组件中增加DBDemo适配，这样注册完后sla列表就能正常展示****

    ![](figures/zh-cn_image_0000002408766774.png)

    ![](figures/zh-cn_image_0000002411792094.png)

3.  select-sla组件中适配DBDemo类型，Common指的是金银铜，DBDemo指的是上一步创建的SLA，不配置默认只会查询金银铜策略。

    ![](figures/zh-cn_image_0000002408926610.png)

4.  这里需要检查database-template.component中getProtectType函数。该函数按照activeIndex返回类型，默认会返回ProtectResourceCategory.GeneralDB。

    ![](figures/zh-cn_image_0000002442445905.png)

    ProtectService会按照getProtectType返回的type去protect-config中寻找对应的组件。

    ![](figures/zh-cn_image_0000002442325973.png)

    如果 getProtectType不修改，就会使用默认的GeneralDB配置

    ![](figures/zh-cn_image_0000002408766762.png)

    如果protect-config.ts中的PROTECTION\_CONFIG无法满足现有的需求，可以像下面这样手动配置一下。

    ![](figures/zh-cn_image_0000002408926618.png)

    ![](figures/zh-cn_image_0000002442445917.png)

5.  还有protect.service.ts需要修改，createProtect和modifyProtect需要按照应用分类执行对应的函数。传入类型是GeneralDB的话默认会使用protectDatabases函数，这里按需适配。

    ![](figures/zh-cn_image_0000002408766802.png)

6.  以上步骤完成后，点击保护会看到如下界面。

    ![](figures/zh-cn_image_0000002412479652.png)

7.  点击保护完成后，修改take-manual-bakcup.component组件，让Demo支持全量和日志备份

    ![](figures/zh-cn_image_0000002408766794.png)

8.  修改成功后手动备份展示如下，支持的策略就是上面写的全量和日志。

    ![](figures/zh-cn_image_0000002445919605.png)

三、恢复

1.  适配资源详情中的副本列表，修改resource-detail.service.ts，加入Demo类型

    ![](figures/zh-cn_image_0000002408926650.png)

    作用是点击资源名称时，会弹出资源详情抽屉，可以查看总览、副本数据以及任务

    ![](figures/zh-cn_image_0000002412480928.png)

2.  在app/business/explore/copy-data中新增copy-demo-db组件，

    ng g m copy-demo-db --routing

    ng g c copy-demo-db --module=copy-demo-db

    然后在routing module中默认匹配Demo组件

    ![](figures/zh-cn_image_0000002442445901.png)

    将这个module引入copy-database-routing.module.ts中

    ![](figures/zh-cn_image_0000002408766798.png)

    html中使用公用组件

    ![](figures/zh-cn_image_0000002442445925.png)

    ts中定义header和resourceType

    ![](figures/zh-cn_image_0000002442445897.png)

3.  备份完成后就能在数据利用里看到副本

    ![](figures/zh-cn_image_0000002445961273.png)

4.  在protection/database/demo-db中创建组件demo-db-restore，将其加入到restore.service.ts中

    ![](figures/zh-cn_image_0000002442325965.png)

    点击恢复功能可以看到DemoDbRestore已生效。

    ![](figures/zh-cn_image_0000002445963425.png)

5.  恢复组件中同样需要使用lv-form表单和实现restore函数，restore函数调用RestoreService.CreateRestoreTask就能下发恢复任务

    ![](figures/zh-cn_image_0000002442325969.png)

### 6.2.2. 控制面插件Demo<a name="ZH-CN_TOPIC_0000002442445777"></a>

1. 公共部分的修改

新增文件集插件应用时，首先需要新增SubTypeEnum，这里以新增DBDEMO为例。

1.1 在/REST\_API/src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/common/enums/resource\_enum.py文件中，classResourceSubTypeWithOrderEnum\(Enum\)类中新增以下代码:

```
DEMODB = ("DBDemo", 211)
```

class ResourceSubTypeEnum\(str, Enum\)类中新增以下代码：

```
DEMODB = "DBDemo"
```

1.2 在/REST\_API/src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-common/src/main/java/openbackup/system/base/sdk/resource/model/ResourceSubTypeEnum.java文件中，publicenumResourceSubTypeEnum类中新增以下代码：

```
/**
 * DemoDB subType
 */
DEMODB(211, "DBDemo", "DBDemo"),
```

1.3 新增高级保护参数，在/REST\_API/src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/protection/object/schemas/extends/params/ 新增文件 virtual\_demo\_ext\_param.py, 如下

```
from typing import List, Optional
from pydantic import Field
from app.common.enums.resource_enum import ResourceSubTypeEnum
from app.protection.object.schemas.extends.base_ext_param import BaseExtParam
from app.protection.object.schemas.extends.params.hbase_ext_param import PROTECTION_REGEX


class DemoProtectionExtParam(BaseExtParam):
    """
    校验DemoDB保护的参数
    """

    @staticmethod
    def support_values() -> List[object]:
        return [ResourceSubTypeEnum.DEMODB]
```

在src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-framework/pm-access-framework/pm-protection-access-framework/src/main/resources/config/application/agent-application.yaml新增以下类

```
- appLabel: DEMODB
  appValue: DEMODB
  pluginName: GeneralDBPlugin
```

2. DBDEMO PM插件的实现

虚拟化PM插件demo的代码存放位置为src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-plugins/pm-database-plugins/pm-demodb-protection-plugin

对于备份流程，需要创建以下几个文件，并对主要的函数进行实现，如图所示：

![](figures/zh-cn_image_0000002412611666.png)

2.1 DemoDBProvider.java

DemoDBProvider 是一个实现了 DatabaseEnvironmentProvider 接口的 Spring 组件，专门负责识别、注册和处理类型为 DEMO\_DB 的数据库资源环境，用于在资源发现与保护策略配置流程中完成对 DemoDB 类型实例的适配，具体实现如下:

```
package openbackup.demodb.protection.access.provider;
 
import lombok.extern.slf4j.Slf4j;
import openbackup.data.access.framework.core.manager.ProviderManager;
import openbackup.data.protection.access.provider.sdk.plugin.PluginConfigManager;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.database.base.plugin.provider.DatabaseEnvironmentProvider;
 
import org.springframework.stereotype.Component;
 
@Slf4j
@Component
public class DemoDBProvider extends DatabaseEnvironmentProvider {
 
    /**
     * 构造方法
     *
     * @param providerManager provider管理器
     * @param pluginConfigManager 插件配置管理器
     * @param resourceService 资源服务
     */
    public DemoDBProvider(ProviderManager providerManager, PluginConfigManager pluginConfigManager,
        ResourceService resourceService) {
        super(providerManager, pluginConfigManager);
    }
 
    @Override
    public boolean applicable(String resourceSubType) {
        return ResourceSubTypeEnum.DEMODB.getType().equals(resourceSubType);
    }
 
    @Override
    public void register(ProtectedEnvironment environment) {
        log.info("start to check demo single node: {}.", environment.getName());
    }
}
```

2.2 DemoDBAgentProvider.java

DemoDBAgentProvider是一个实现DataBaseAgentSelector接口的 Spring组件，用于根据资源类型（ DEMO\_DB）选择合适的代理节点（Agent）来执行后续操作，具体实现如下:

```
package openbackup.demodb.protection.access.provider;
import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import openbackup.demodb.protection.access.service.DemoService;
import openbackup.data.access.framework.agent.DataBaseAgentSelector;
import openbackup.data.protection.access.provider.sdk.agent.AgentSelectParam;
import openbackup.data.protection.access.provider.sdk.base.Endpoint;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.common.utils.json.JsonUtil;
import org.springframework.stereotype.Component;
import java.util.List;
/**
 * Demo的插件选择
 *
 */
@Slf4j
@Component
@AllArgsConstructor
public class DemoDBAgentProvider extends DataBaseAgentSelector {
    private final DemoService demoService;
    @Override
    public List<Endpoint> getSelectedAgents(AgentSelectParam agentSelectParam) {
        log.info("================== GOT HERE======================{}=", JsonUtil.json(agentSelectParam));
        if (ResourceSubTypeEnum.DEMODB.getType().equals(agentSelectParam.getResource().getSubType())) {
            List<Endpoint> ret = super.getSelectedAgents(agentSelectParam);
            log.info("================== GOT HERE END======================{}=", JsonUtil.json(ret));
            return ret;
        }
        List<Endpoint> ret = demoService.getEndpointList(agentSelectParam.getResource().getUuid());
        log.info("================== GOT HERE END2======================{}=", JsonUtil.json(ret));
        return ret;
    }
    @Override
    public boolean applicable(AgentSelectParam agentSelectParam) {
        log.info("================== GOT HERE======================{}=", JsonUtil.json(agentSelectParam));
        String subType = agentSelectParam.getResource().getSubType();
        return ResourceSubTypeEnum.DEMODB.getType().equals(subType)
                || ResourceSubTypeEnum.DEMODB.getType().equals(subType);
    }
}
```

2.3 DemoServiceImpl.java

DemoServiceImpl，它是 DemoService 接口的具体实现类，负责为 DemoDB 类型资源 提供集群信息查询、环境校验、Agent 节点获取等功能，具体信息如下:

```
package openbackup.demodb.protection.access.service.impl;
import lombok.extern.slf4j.Slf4j;
import openbackup.demodb.protection.access.service.DemoService;
import openbackup.data.access.client.sdk.api.framework.agent.dto.AppEnvResponse;
import openbackup.data.access.client.sdk.api.framework.agent.dto.HostDto;
import openbackup.data.access.client.sdk.api.framework.agent.dto.NodeInfo;
import openbackup.data.access.framework.core.agent.AgentUnifiedService;
import openbackup.data.protection.access.provider.sdk.base.Authentication;
import openbackup.data.protection.access.provider.sdk.base.Endpoint;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.enums.RestoreModeEnum;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.data.protection.access.provider.sdk.restore.v2.RestoreTask;
import openbackup.database.base.plugin.common.DatabaseConstants;
import openbackup.database.base.plugin.utils.AgentDtoUtil;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.sdk.copy.CopyRestApi;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.copy.model.CopyGeneratedByEnum;
import openbackup.system.base.sdk.resource.enums.LinkStatusEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.sdk.resource.model.ResourceTypeEnum;
import org.springframework.stereotype.Service;
import org.springframework.util.CollectionUtils;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.Set;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.ForkJoinPool;
import java.util.concurrent.RecursiveTask;
import java.util.stream.Collectors;
/**
 * Demo集群查询、校验的类
 *
 */
@Slf4j
@Service
public class DemoServiceImpl implements DemoService {
    private static final Integer THREAD_POOL_NUM = 5;
    private final ResourceService resourceService;
    private final AgentUnifiedService agentUnifiedService;
    private final CopyRestApi copyRestApi;
    /**
     * 构造方法
     *
     * @param resourceService 资源服务接口
     * @param agentUnifiedService agent接口实现
     * @param copyRestApi 副本查询接口
     */
    public DemoServiceImpl(ResourceService resourceService, AgentUnifiedService agentUnifiedService,
                             CopyRestApi copyRestApi) {
        this.resourceService = resourceService;
        this.agentUnifiedService = agentUnifiedService;
        this.copyRestApi = copyRestApi;
    }
    /**
     * 查询并校验集群实例
     *
     * @param resource 资源
     * @return 集群查询结果
     */
    @Override
    public List<AppEnvResponse> check(ProtectedResource resource) {
        List<ProtectedResource> instances = resource.getDependencies().get(DatabaseConstants.CHILDREN);
        List<AppEnvResponse> appEnvResponseList = queryClusterInfo(instances);
        // 校验集群实例的一致性
        checkClusterConsistence(appEnvResponseList, instances);
        return appEnvResponseList;
    }
    @Override
    public List<AppEnvResponse> queryClusterInfo(List<ProtectedResource> instances) {
        updateAuth(instances);
        int taskNum = Math.min(THREAD_POOL_NUM, instances.size());
        ForkJoinPool forkJoinPool = new ForkJoinPool(taskNum);
        List<AppEnvResponse> appEnvResponseList = new ArrayList<>();
        try {
            appEnvResponseList = forkJoinPool.submit(new RecursiveTask<List<AppEnvResponse>>() {
                @Override
                protected List<AppEnvResponse> compute() {
                    return getClusterInfoFromAgent(instances);
                }
            }).get();
        } catch (InterruptedException | ExecutionException e) {
            log.error("Demo query cluster info thread exception: ", e);
        }
        return appEnvResponseList;
    }
    private void updateAuth(List<ProtectedResource> instances) {
        instances.forEach(instance -> {
            if (instance.getAuth().getAuthType() != 1 && VerifyUtil.isEmpty(instance.getAuth().getAuthPwd())) {
                ProtectedResource oldInstance = resourceService.getResourceById(instance.getUuid())
                        .orElseThrow(() -> new LegoCheckedException(CommonErrorCode.OBJ_NOT_EXIST));
                instance.getAuth().setAuthPwd(oldInstance.getAuth().getAuthPwd());
            }
        });
    }
    private List<AppEnvResponse> getClusterInfoFromAgent(List<ProtectedResource> instances) {
        return instances.parallelStream().map(instance -> {
            ProtectedEnvironment environment = queryAgentEnvironment(instance);
            return agentUnifiedService.getClusterInfoNoRetry(instance, environment);
        }).collect(Collectors.toList());
    }
    /**
     * 从单实例的dependency里，获取对应的Agent主机
     *
     * @param instance 单实例
     * @return Agent主机信息
     */
    @Override
    public ProtectedEnvironment queryAgentEnvironment(ProtectedResource instance) {
        List<ProtectedResource> agentResources = instance.getDependencies().get(DatabaseConstants.AGENTS);
        if (VerifyUtil.isEmpty(agentResources)) {
            log.error("Single instance dependency agent is empty.");
            throw new LegoCheckedException(CommonErrorCode.SYSTEM_ERROR, "Single instance dependency agent is empty.");
        }
        String agentUuid = agentResources.get(0).getUuid();
        return getEnvironmentById(agentUuid);
    }
    @Override
    public ProtectedEnvironment getEnvironmentById(String envId) {
        Optional<ProtectedResource> resOptional = resourceService.getResourceById(envId);
        if (resOptional.isPresent() && resOptional.get() instanceof ProtectedEnvironment) {
            return (ProtectedEnvironment) resOptional.get();
        }
        throw new LegoCheckedException(CommonErrorCode.OBJ_NOT_EXIST, "Protected environment is not exists!");
    }
    private void checkClusterConsistence(List<AppEnvResponse> appEnvResponseList, List<ProtectedResource> instances) {
        // 检查集群查询的返回结果是否为空
        checkClusterResponse(appEnvResponseList);
        List<AppEnvResponse> existingResponseList = appEnvResponseList.stream()
                .filter(response -> response.getNodes() != null)
                .collect(Collectors.toList());
        // 检查注册的实例是否属于同一个集群
        checkIsSameCluster(existingResponseList);
        // 检查注册的实例是否包含所有节点
        checkIsIncludeAllNodes(existingResponseList, instances);
        existingResponseList.forEach(response -> {
            // 检查节点的实例状态，节点离线不允许注册
            checkInstanceStatus(response);
        });
    }
    private void checkClusterResponse(List<AppEnvResponse> appEnvResponseList) {
        if (VerifyUtil.isEmpty(appEnvResponseList)) {
            log.error("The Demo cluster query result is empty.");
            throw new LegoCheckedException(CommonErrorCode.CLUSTER_NODES_QUERY_FAILED,
                    "The Demo cluster query result is empty.");
        }
        boolean isEmptyNodes = appEnvResponseList.stream()
                .anyMatch(response -> VerifyUtil.isEmpty(response.getNodes()));
        if (isEmptyNodes) {
            log.error("The Demo cluster query nodes is empty.");
            throw new LegoCheckedException(CommonErrorCode.CLUSTER_NODES_QUERY_FAILED,
                    "The Demoemo cluster query nodes is empty.");
        }
    }
    private void checkIsSameCluster(List<AppEnvResponse> existingResponseList) {
        Set<String> firstIpAndPortSet = getIpAndPortSet(existingResponseList, 0);
        for (int i = 1; i < existingResponseList.size(); i++) {
            Set<String> otherIpAndPortSet = getIpAndPortSet(existingResponseList, i);
            if (!otherIpAndPortSet.containsAll(firstIpAndPortSet)) {
                log.error("The Demo registered instances are not in the same cluster.");
                throw new LegoCheckedException(CommonErrorCode.INSTANCES_NOT_BELONG_SAME_CLUSTER,
                        "The Demo registered instances are not in the same cluster.");
            }
        }
    }
    private void checkIsIncludeAllNodes(List<AppEnvResponse> existingResponseList, List<ProtectedResource> instances) {
        boolean isIncludeAllNodes = existingResponseList.stream()
                .anyMatch(response -> instances.size() < response.getNodes().size());
        if (isIncludeAllNodes) {
            log.error("The Demo registered instances are not included all node.");
            throw new LegoCheckedException(CommonErrorCode.NOT_INCLUDE_ALL_CLUSTER_INSTANCES,
                    "The Demo registered instances are not included all node.");
        }
    }
    private Set<String> getIpAndPortSet(List<AppEnvResponse> existingResponseList, int index) {
        return existingResponseList.get(index)
                .getNodes()
                .stream()
                .map(node -> connectIpAndPort(node.getEndpoint(), node.getExtendInfo().get(DatabaseConstants.PORT)))
                .collect(Collectors.toSet());
    }
    private void checkInstanceStatus(AppEnvResponse response) {
        List<String> offLineNodes = response.getNodes()
                .stream()
                .filter(nodeInfo -> isInstanceOffline(nodeInfo))
                .map(NodeInfo::getUuid)
                .collect(Collectors.toList());
        if (!VerifyUtil.isEmpty(offLineNodes)) {
            log.error("The Demo nodes:{} is offline.", offLineNodes);
            throw new LegoCheckedException(CommonErrorCode.RESOURCE_LINK_STATUS_OFFLINE,
                    "The Demo nodes is offline.");
            }
    }
    private boolean isInstanceOffline(NodeInfo nodeInfo) {
        return false;
    }
    private String connectIpAndPort(String ip, String port) {
        return ip + DatabaseConstants.IP_PORT_SPLIT_CHAR + port;
    }


    /**
     * 针对单机，添加nodes
     *
     * @param agents agents
     * @return nodes列表
     */
    @Override
    public List<TaskEnvironment> buildTaskHosts(List<Endpoint> agents) {
        if (CollectionUtils.isEmpty(agents)) {
            return Collections.emptyList();
        }
        return agents.stream()
                .map(agent -> agentUnifiedService.getHost(agent.getIp(), agent.getPort()))
                .map(AgentDtoUtil::toTaskEnvironment)
                .collect(Collectors.toList());
    }

    /**
     * 从集群实例中获取子实例
     *
     * @param clusterInstanceUuid 集群实例uuid
     * @return 子实例列表
     */
    private List<ProtectedResource> getSubInstanceByClusterInstance(String clusterInstanceUuid) {
        ProtectedResource clusterInstanceResource = resourceService.getResourceById(clusterInstanceUuid)
                .orElseThrow(() -> new LegoCheckedException(CommonErrorCode.OBJ_NOT_EXIST));
        Map<String, List<ProtectedResource>> dependencies = clusterInstanceResource.getDependencies();
        return dependencies.get(DatabaseConstants.CHILDREN);
    }
    /**
     * 根据Agent主机信息，获取Agent主机的Endpoint
     *
     * @param environment Agent环境信息
     * @return Agent对应的Endpoint信息
     */
    @Override
    public Endpoint getAgentEndpoint(ProtectedEnvironment environment) {
        if (VerifyUtil.isEmpty(environment.getUuid()) || VerifyUtil.isEmpty(environment.getEndpoint())
                || VerifyUtil.isEmpty(environment.getPort())) {
            throw new LegoCheckedException(CommonErrorCode.SYSTEM_ERROR, "demo agent environment lack require msg.");
        }
        return new Endpoint(environment.getUuid(), environment.getEndpoint(), environment.getPort());
    }
    /**
     * 获取agent列表
     *
     * @param uuid 环境的uuid
     * @return agent列表
     */
    @Override
    public List<Endpoint> getEndpointList(String uuid) {
        List<Endpoint> endpointList = new ArrayList<>();
        List<ProtectedResource> subInstances = getSubInstanceByClusterInstance(uuid);
        // 遍历子实例信息
        for (ProtectedResource subInstance : subInstances) {
            // 从子实例的dependency里，获取子实例对应的Agent主机
            ProtectedEnvironment agentEnv = queryAgentEnvironment(subInstance);
            // 获取agent的endpoint信息
            Endpoint endpoint = getAgentEndpoint(agentEnv);
            boolean isEndpointExist = endpointList.stream()
                    .anyMatch(subEndpoint -> subEndpoint.getId().equals(endpoint.getId()));
            if (!isEndpointExist) {
                endpointList.add(endpoint);
            }
        }
        return endpointList;
    }
}
```

3. 编译构建

对于新增PM插件DBDEMO，需要修改以下工程构建文件（需要根据实际情况修改）

3.1 在pm-database-plugins目录下的pom.xml中的module标签中新增以下代码:

```
<module>pm-eccoracle-protection-plugin</module>
```

3.2 在pm-demodb-protection-plugin目录下新增pom.xml，内容如下

```
<?xml version="1.0" encoding="UTF-8"?>
<!--
  This file is a part of the open-eBackup project.
  This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
  If a copy of the MPL was not distributed with this file, You can obtain one at
  http://mozilla.org/MPL/2.0/.

  Copyright (c) [2024] Huawei Technologies Co.,Ltd.

  THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
  EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
  MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
  -->

<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <parent>
        <artifactId>pm-system-base</artifactId>
        <groupId>com.huawei.oceanprotect</groupId>
        <version>0.0.1</version>
        <relativePath>../../../pom.xml</relativePath>
    </parent>
    <modelVersion>4.0.0</modelVersion>
    <artifactId>pm-demodb-protection-plugin</artifactId>
    <dependencies>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework</groupId>
            <artifactId>spring-context</artifactId>
        </dependency>
        <dependency>
            <groupId>com.huawei.oceanprotect</groupId>
            <artifactId>pm-access-provider-sdk</artifactId>
        </dependency>
        <dependency>
            <groupId>com.huawei.oceanprotect</groupId>
            <artifactId>pm-resource-access-framework</artifactId>
        </dependency>
        <dependency>
            <groupId>com.huawei.oceanprotect</groupId>
            <artifactId>pm-common</artifactId>
        </dependency>
        <dependency>
            <groupId>com.huawei.oceanprotect</groupId>
            <artifactId>pm-database-base-plugin</artifactId>
            <version>0.0.1</version>
            <scope>compile</scope>
        </dependency>
    </dependencies>
    <properties>
        <maven.compiler.source>8</maven.compiler.source>
        <maven.compiler.target>8</maven.compiler.target>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    </properties>
</project>
```

### 6.2.3. 数据库插件Demo<a name="ZH-CN_TOPIC_0000002408766606"></a>

**conf配置文件<a name="section5958413104117"></a>**

在新增数据库插件应用时，首先需要在/code/src/AppPlugins/database/applications/conf目录中创建DBDemo.conf文件，用于对接数据库框架，该配置文件定义了主要接口和其对应的执行脚本的路径和参数。

![](figures/zh-cn_image_0000002446180765.png)

在DBDemo.conf文件中配置资源接入和备份所需要的接口和具体实现的python文件位置和参数，如下：

```
{
    "CheckApplication": {
        "linux": {
            "action": "demo/demodb/test.py CheckApplication",
            "progress":""
        }
    },
    "QueryCluster": {
        "linux": {
            "action": "demo/demodb/test.py QueryCluster",
            "progress": ""
        }
    },
    "ListApplicationResourceV2": {
        "linux": {
            "action": "demo/demodb/test.py ListApplicationResourceV2",
            "progress": ""
        }
    },
    "CheckBackupJobType": {
        "linux": {
            "action": "demo/demodb/test.py CheckBackupJobType",
            "progress": ""
        }
    },
    "QueryJobPermission": {
        "linux": {
            "action": "demo/demodb/test.py QueryJobPermission",
            "progress": ""
        }
    },
    "AllowBackupInLocalNode": {
        "linux": {
            "action": "demo/demodb/test.py AllowBackupInLocalNode",
            "progress": ""
        }
    },
    "AllowBackupSubJobInLocalNode": {
        "linux": {
            "action": "demo/demodb/test.py AllowBackupSubJobInLocalNode",
            "progress": ""
        }
    },
    "BackupPrerequisite": {
        "linux": {
            "action": "demo/demodb/test.py BackupPrerequisite",
            "progress": ""
        }
    },
    "BackupGenSubJob": {
        "linux": {
            "action": "demo/demodb/test.py BackupGenSubJob",
            "progress": ""
        }
    },
    "Backup": {
        "linux": {
            "action": "demo/demodb/test.py Backup",
            "progress": ""
        }
    },
    "BackupPostJob": {
        "linux": {
            "action": "demo/demodb/test.py BackupPostJob",
            "progress": ""
        }
    },
}

```

根据conf文件中的action值实现的对应位置的python函数，数据库demo使用**demo/demodb/test.py**作为参考，具体实现如下：

```
import sys
from common.process_handle import process_handle
from demo.demodb.common.log import log
from demo.demodb.handle.resource.resource_ability import ResourceAbility
from demo.demodb.handle.backup.backup_ability import BackupAbility
from demo.demodb.handle.job.job_ability import JobAbility
from process_handle import process_handle_demo
fun = {
    ## 资源接入    
    'CheckApplication': ResourceAbility.check_application,
    'QueryCluster': ResourceAbility.query_cluster,
    'ListApplicationResourceV2': ResourceAbility.list_application_v2,
    ## 备份
    'QueryBackupCopy': BackupAbility.query_backup_copy,
    'AllowBackupInLocalNode': BackupAbility.allow_backup_in_local_node,
    'AllowBackupSubJobInLocalNode': BackupAbility.allow_backup_sub_job_in_local_node,
    'CheckBackupJobType': BackupAbility.check_backup_job_type,
    'BackupPrerequisite': BackupAbility.backup_prerequisite,
    'BackupPrerequisiteProgress': BackupAbility.backup_prerequisite_progress,
    'BackupGenSubJob': BackupAbility.backup_gen_sub_job,
    'Backup': BackupAbility.backup,
    'BackupPostJob': BackupAbility.backup_post_job,
    'BackupPostJobProgress': BackupAbility.backup_post_job_progress,
    'QueryBackupCopy': BackupAbility.query_backup_copy,
    'QueryJobPermission': JobAbility.query_job_permission,
}
if __name__ == '__main__':
    log.info("Enter DEMO Plugin process")
    print("Start DEMO Plugin")
    print(f'sys.argv is {sys.argv}, sys.stdin is {sys.stdin}, fun is {fun}')
    process_handle_demo(log, sys.argv, sys.stdin, fun)
    log.info("TEST DEMO process finished")
```

通过命令模式实现轻量级插件化架构，使其具有高扩展性，可以通过添加或修改命令映射快速新增和修改功能。

完成相应的函数映射后，就要实现backup流程所需接口的具体逻辑，为实现一个数据库demo我们需要实现以下结构

![](figures/zh-cn_image_0000002412594246.png)

**数据库备份流程<a name="section69614271849"></a>**

在resource\_ability.py文件中实现如下接口用于完成资源接入，实现相关任务流程打印和任务上报能力:

```
from common.common import exter_attack, output_result_file, report_job_details
from common.common_models import SubJobDetails, LogDetail
from common.common_models import ActionResult
from common.const import ExecuteResultEnum, SubJobStatusEnum
from demo.demodb.common.log import log
from typing import List
from pydantic import BaseModel, Field
class Resource(BaseModel):
    id: str = Field(default=None, description='id')
    name: str = Field(default=None, description='name')
    type: str = Field(default=None, description='type')
    sub_type: str = Field(default=None, description='subType', alias='subType')
    parent_id: str = Field(default=None, description='parentId', alias='parentId')
    parent_name: str = Field(default=None, description='parentName', alias='parentName')
    extend_info: dict = Field(None, description='extend_info', alias='extendInfo')
class ListAppV2Response(BaseModel):
    resource_list: List[Resource] = Field(default=[], description='resource list', alias='resourceList')
    page_no: int = Field(default=0, description='页号', alias='pageNo')
    pages: int = Field(default=1, description='总页数')
    page_size: int = Field(default=200, description='页大小', alias='pageSize')
    total: int = Field(default=0, description='总大小')
class ResourceAbility:
    def check_application(req_id, job_id, sub_id, data):
        """
        req_id: 请求id
        job_id: 任务id
        sub_id: 子任务id
        data:
        通用接口: 检查项目连通性
        """
        log.info(f"step 1-1: Start to check application.")
        ## 构建返回文件，demo默认返回操作成功
        check_output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        log.info(f"req id is {req_id} job_id is {job_id}")
        output_result_file(req_id, check_output.dict(by_alias=True))
        log.info(f"step 1-1: end to check application.")
        return True

    def query_cluster(req_id, job_id, sub_id, data):
        """
        req_id: 请求id
        job_id: 任务id
        sub_id: 子任务id
        data:
        通用接口: 查询项目版本
        """
        log.info(f"step 1-2: start to query_cluster.")
        log_detail = LogDetail(logInfo="plugin_task_subjob_success_label",
                               logLevel=1)
        report_job_details(req_id,
                           SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, logDetail=[log_detail],
                                         taskStatus=SubJobStatusEnum.COMPLETED.value))
        log.info(f"step 1-2: end to query_cluster.")
        return True

    def list_application_v2(req_id, job_id, sub_id, data):
        """
        req_id: 请求id
        job_id: 任务id
        sub_id: 子任务id
        data:
        通用接口: 查询实例列表
        """
        log.info(f"step 1-3: start to list application v2.")
        check_output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        response = ListAppV2Response()
        response.total = 1
        output_result_file(req_id, response.dict(by_alias=True))
        log.info(f"step 1-3: end to list application v2.")
        return True
```

在backup\_ability.py文件中实现如下接口用于完成备份流程，实现相关任务流程打印和任务上报能力:

```
import subprocess
import os
from common.common import output_result_file
from common.const import ExecuteResultEnum, SubJobStatusEnum
from common.common_models import ActionResult
from demo.demodb.common.log import log
from demo.demodb.handle.backup.demodb_backup_service import DemoDBBackupService
from common.common_models import ActionResult, SubJobDetails
from common.const import ExecuteResultEnum, CMDResult, SubJobStatusEnum
from common.common_models import SubJobDetails, LogDetail
from common.util.exec_utils import exec_overwrite_file
class BackupAbility:
    def __init__(self):
        pass

    @staticmethod
    def allow_backup_in_local_node(req_id, job_id, sub_id, json):
        return DemoDBBackupService.allow_backup_in_local_node(req_id, job_id, sub_id)
    @staticmethod
    def allow_backup_sub_job_in_local_node(req_id, job_id, sub_id, json):
        log.info(
            f'start allow_backup_sub_job_in_local_node, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.allow_backup_in_local_node(req_id, job_id, sub_id)
    @staticmethod
    def query_backup_copy(req_id, job_id, sub_id, json):
        log.info(
            f'start query_backup_copy, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.query_backup_copy(req_id, job_id, sub_id)
    @staticmethod
    def check_backup_job_type(req_id, job_id, sub_id, json):
        log.info(
            f'start check_backup_job_type, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.check_backup_job_type(req_id, job_id, sub_id, json)
    @staticmethod
    def backup_prerequisite(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_prerequisite, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_pre_job(req_id, job_id, sub_id, json)
    @staticmethod
    def backup_prerequisite_progress(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_prerequisite_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_prerequisite_progress(req_id, job_id, sub_id, json)
    @staticmethod
    def backup_gen_sub_job(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_gen_sub_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_gen_sub_job(req_id, job_id, sub_id, json)
    @staticmethod
    def backup(req_id, job_id, sub_id, json):
        log.info(
            f'start backup, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        output_result_file(req_id, output.dict(by_alias=True))
        def get_install_head_path():
            """ 
            功能描述: 通过环境变量获取agent安装目录
            参数：无
            linux路径: /opt/DataBackup/ProtectClient/ProtectClient-E/log/Plugins/GeneralDBPlugin  
            windows路径:C:\DataBackup\ProtectClient\ProtectClient-E\log\Plugins\GeneralDBPlugin
            默认返回值: 1.Linux:/opt  2.Windows: C:
            """
            return os.getenv("DATA_BACKUP_AGENT_HOME")
        sub_dict = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, taskStatus=SubJobStatusEnum.COMPLETED.value)
        env_path = get_install_head_path()
        interface_name = "ReportJobDetails"
        PARAM_FILE_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/tmp"
        RESULT_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/stmp"
        INPUT_FILE_PREFFIX = "rpcInput"
        OUTPUT_FILE_PREFFIX = "rpcOutput"
        input_file_path = os.path.join(PARAM_FILE_PATH, INPUT_FILE_PREFFIX + str(req_id))
        output_file_path = os.path.join(RESULT_PATH, OUTPUT_FILE_PREFFIX + str(req_id))
        RPC_TOOL = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/bin/rpctool.sh"
        exec_overwrite_file(input_file_path, sub_dict.dict(by_alias=True))
        cmd = f"sh {RPC_TOOL} {interface_name} {input_file_path} {output_file_path}"
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True
        )
        return ExecuteResultEnum.SUCCESS
    @staticmethod
    def backup_post_job(req_id, job_id, sub_id, json):
        log.info(
            f'start execute backup_post_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        output_result_file(req_id, output.dict(by_alias=True))
        def get_install_head_path():
            """ 
            功能描述: 通过环境变量获取agent安装目录
            参数：无
            linux路径: /opt/DataBackup/ProtectClient/ProtectClient-E/log/Plugins/GeneralDBPlugin  
            windows路径:C:\DataBackup\ProtectClient\ProtectClient-E\log\Plugins\GeneralDBPlugin
            默认返回值: 1.Linux:/opt  2.Windows: C:
            """
            return os.getenv("DATA_BACKUP_AGENT_HOME")
        sub_dict = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, taskStatus=SubJobStatusEnum.COMPLETED.value)
        env_path = get_install_head_path()
        interface_name = "ReportJobDetails"
        PARAM_FILE_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/tmp"
        RESULT_PATH = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/stmp"
        INPUT_FILE_PREFFIX = "rpcInput"
        OUTPUT_FILE_PREFFIX = "rpcOutput"
        input_file_path = os.path.join(PARAM_FILE_PATH, INPUT_FILE_PREFFIX + str(req_id))
        output_file_path = os.path.join(RESULT_PATH, OUTPUT_FILE_PREFFIX + str(req_id))
        RPC_TOOL = f"{env_path}/DataBackup/ProtectClient/Plugins/GeneralDBPlugin/bin/rpctool.sh"
        exec_overwrite_file(input_file_path, sub_dict.dict(by_alias=True))
        cmd = f"sh {RPC_TOOL} {interface_name} {input_file_path} {output_file_path}"
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True
        )
        return ExecuteResultEnum.SUCCESS
    @staticmethod
    def backup_post_job_progress(req_id, job_id, sub_id, json):
        log.info(
            f'start backup_prerequisite_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        return DemoDBBackupService.backup_post_job_progress(req_id, job_id, sub_id, json)
```

>![](public_sys-resources/icon-note.gif) **说明：** 
>接口实现函数退出之前需要上报任务状态，否则agent收不到任务状态会导致agent和UBC认为任务未完成，不会下发下一个阶段的任务。
>同时在生成子任务的流程中需要生成一个子任务，否则子任务列表为空。在这种情况下，生成子任务函数后会agent会直接调用后置任务，不会调用执行子任务。
>新增数据库插件后需要在plugin\_attribute\_1.0.0.json中增加6.2.2中新增的subType，否则在注册时会出现无法选中新增数据库类型的客户端。

## 6.3. 虚拟化Demo<a name="ZH-CN_TOPIC_0000002442325809"></a>




### 6.3.1. 界面插件Demo<a name="ZH-CN_TOPIC_0000002442445757"></a>

虚拟化和其他类型的应用有一些区别，左侧是一棵树接口，右侧是对应节点下的子资源表格。所以需要适配的点相比其他类型会多一些。

一、资源接入

1.  创建组件和模块

    ng g m virtualization-demo --routing

    ng g c virtualization-demo --module=virtualization-demo

2.  修改全局文件data-map.config.ts 在Resource\_Type、Application\_Type中增加类型

    ![](figures/zh-cn_image_0000002445193981.png)

    ![](figures/zh-cn_image_0000002446175081.png)

    protection.const.ts的ResourceType、VM\_ICONS和ApplicationType中增加类型

    ![](figures/zh-cn_image_0000002412736366.png)

    ![](figures/zh-cn_image_0000002446175949.png)

    ![](figures/zh-cn_image_0000002446177293.png)

    resource-catalogs.const.ts的RESOURCE\_CATALOGS 中CatalogName.Virtualization下增加类型

    ![](figures/zh-cn_image_0000002412740318.png)

    permission.consts.ts 中新增保护路由和副本数据路由，然后将路由加到下方的URL\_PERMISSION权限表中

    ![](figures/zh-cn_image_0000002442492933.png)

    app-utils.service.ts中virtualization中新增类型

    ![](figures/zh-cn_image_0000002446060689.png)

3.  修改app.component.ts和virtualization-routing.module.ts

    ![](figures/zh-cn_image_0000002442976577.png)

    ![](figures/zh-cn_image_0000002409577388.png)

    ![](figures/zh-cn_image_0000002409580500.png)

4.  virtualization-demo组件中，引入虚拟化公共组件aui-virtualization-base，传入type=ReosurceType.DemoVirtualization

    ![](figures/zh-cn_image_0000002443902473.png)

5.  接着修改上述公用组件virtualization-base的getAllTabs，该函数控制虚拟化下展示哪些子类型。

    每一个tab子项格式如下

    ```
    {
      id: 'vm',
      subType: DataMap.Resource_Type.DemoVirtualizationVm.value,
      label: this.i18n.get('虚拟机'),
      hidden: false,
      hiddenFn: (node: any) => {
        return false;
      },
      resourceTotal: 0
    }
    ```

    适配完后，界面如下

    ![](figures/zh-cn_image_0000002445272509.png)

6.  此时的注册功能还没有实现，点击注册会一片空白。所以接下来要创建注册组件，然后将注册组件写在virtualization-base组件的getRegisterModalExt中

    ng g m demo-register

    ng g c demo-register --module=demo-register

    ![](figures/zh-cn_image_0000002446181077.png)

    然后点击注册，可见注册组件已被成功引入。

    ![](figures/zh-cn_image_0000002443796281.png)

7.  注册组件中使用lv-form实现表单

    ```
    <lv-form [formGroup]="formGroup" class="formGroup">
      <lv-form-item>
        <lv-form-label>
          {{ 'common_name_label' | i18n }}
        </lv-form-label>
        <lv-form-control [lvErrorTip]="baseUtilService.nameErrorTip">
          <input lv-input type="text" formControlName="name"/>
        </lv-form-control>
      </lv-form-item>
    
      <lv-form-item>
        <lv-form-label lvRequired>
          {{ 'protection_clients_label' | i18n }}
        </lv-form-label>
        <lv-form-control>
          <aui-agent-select [lvOptions]="hostOptions" formControlName="agents" lvValueKey="value" lvMode="multiple" isSimple="true">
          </aui-agent-select>
        </lv-form-control>
      </lv-form-item>
    
      <lv-form-item>
        <lv-form-label lvRequired>
          {{'common_ip_address_domain_label' | i18n}}
        </lv-form-label>
        <lv-form-control [lvErrorTip]="baseUtilService.ipErrorTip">
          <input lv-input type="text" formControlName="ip" />
        </lv-form-control>
      </lv-form-item>
    
      <lv-form-item>
        <lv-form-label lvRequired>
          {{'common_port_label' | i18n}}
        </lv-form-label>
        <lv-form-control [lvErrorTip]="baseUtilService.requiredErrorTip">
          <input lv-input type="text" formControlName="port" />
        </lv-form-control>
      </lv-form-item>
    
      <lv-form-item>
        <lv-form-label lvRequired>{{'common_username_label' | i18n}}</lv-form-label>
        <lv-form-control [lvErrorTip]="baseUtilService.requiredErrorTip">
          <input lv-input type="text" formControlName="userName" autocomplete="new-password" />
        </lv-form-control>
      </lv-form-item>
    
      <lv-form-item>
        <lv-form-label lvRequired>{{'common_password_label' | i18n}}</lv-form-label>
        <lv-form-control [lvErrorTip]="baseUtilService.requiredErrorTip">
          <aui-inupt-with-eye formControlName="password" [lvPasteAllowed]="false"></aui-inupt-with-eye>
        </lv-form-control>
      </lv-form-item>
    </lv-form>
    ```

    ts中初始化表单

    ```
    initForm() {
      this.formGroup = this.fb.group({
        name: new FormControl('', {
          validators: [this.baseUtilService.VALID.name()]
        }),
        agents: new FormControl([], {
          validators: [this.baseUtilService.VALID.required()]
        }),
        ip: new FormControl('', {
          validators: [
            this.baseUtilService.VALID.required(),
            this.baseUtilService.VALID.ipv4()
          ]
        }),
        port: new FormControl(333, {
          validators: [
            this.baseUtilService.VALID.required(),
            this.baseUtilService.VALID.integer(),
            this.baseUtilService.VALID.rangeValue(1, 65535)
          ]
        }),
        userName: new FormControl('', {
          validators: [this.baseUtilService.VALID.required()]
        }),
        password: new FormControl('', {
          validators: [this.baseUtilService.VALID.required()]
        })
      });
    }
    ```

    使用clientManagerApiService.queryAgentListInfoUsingGET获取代理主机

    ```
    getHostOptions() {
      const extParams = {
        conditions: JSON.stringify({
          pluginType: `${DataMap.Resource_Type.VirtualDemo.value}Plugin`
        })
      };
      this.appUtilsService.getResourceByRecursion(
        extParams,
        params => this.clientManagerApiService.queryAgentListInfoUsingGET(params),
        resource => {
          this.hostOptions = map(resource, item => ({
            ...item,
            key: item.uuid,
            value: item.uuid,
            label: `${item.name}(${item.endpoint})`,
            isLeaf: true
          }));
        }
      );
    }
    ```

    最后需要实现onOK函数，create函数中调用protectedEnvironmentApiService.RegisterProtectedEnvironment函数

    ```
    getParams() {
      return {
        name: this.formGroup.value.name,
        type: ResourceType.VirtualDemo,
        subType: ResourceType.VirtualDemo,
        endpoint: this.formGroup.value.ip,
        port: this.formGroup.value.port,
        auth: {
          authType: 1,
          authKey: this.formGroup.value.userName,
          authPwd: this.formGroup.value.password,
          extendInfo: {}
        },
        extendInfo: {},
        dependencies: {
          agents: map(this.formGroup.value.agents, item => {
            return { uuid: item };
          }),
          '-agents': []
        }
      };
    }
    
    onOK(): Observable<any> {
      return this.protectedEnvironmentApiService.RegisterProtectedEnviroment({
        RegisterProtectedEnviromentRequestBody: this.getParams()
      });
    }
    ```

    注册组件实现后，需要返回virtualization-base组件适配表单状态监听，增加lvAfterOpen控制注册组件的确认按钮置灰。

    ![](figures/zh-cn_image_0000002411636086.png)

    最后一步在disableBtn中适配Demo

    ![](figures/zh-cn_image_0000002445275705.png)

    再回到界面注册功能已经生效。

    ![](figures/zh-cn_image_0000002445196681.png)

    ![](figures/zh-cn_image_0000002445196757.png)

    二、保护

    1. app-utils.service中定义好类型后，SLA创建界面会自动适配该应用，创建时使用的类型为appUtilsService中记录的slaId。

    ![](figures/zh-cn_image_0000002411594112.png)

    ![](figures/zh-cn_image_0000002411434272.png)

    ![](figures/zh-cn_image_0000002446065049.png)

    3. select-sla组件中适配DBDemo类型，Common指的是金银铜，DemoFileset指的是上一步创建的SLA，不配置默认只会查询金银铜策略。

    ![](figures/zh-cn_image_0000002412587306.png)

    4. 修改protect-config.ts中的PROTECTION\_CONFIG，增加VirtualDemo适配

    ![](figures/zh-cn_image_0000002412748658.png)

    修改protect.service.ts，这里会按照类型执行不同的保护函数，虚拟化执行protectVirtual

    ![](figures/zh-cn_image_0000002412760734.png)

    以上步骤做完后，会看到如下界面。

    ![](figures/zh-cn_image_0000002411614630.png)

    ![](figures/zh-cn_image_0000002446188633.png)

    5. 点击保护完成后，修改take-manual-bakcup.component组件，默认支持全量和增量，可以按照如下格式进行适配。

    ![](figures/zh-cn_image_0000002412750910.png)

    修改成功后手动备份展示如下，支持的策略就是上面写的4种策略。

    ![](figures/zh-cn_image_0000002446070157.png)

    三、恢复

    1. 适配资源详情中的副本列表，这里需要实现summary组件，summary组件中需要调用公用组件resoure-base-info。

    ng g c demo-summary

    然后修改resource-detail.service.ts，加入Demo类型，

    ![](figures/zh-cn_image_0000002446080561.png)

    ![](figures/zh-cn_image_0000002412760998.png)

    summary组件中调用公用组件

    ```
    <resoure-base-info [source]="source" [sourceType]="sourceType"></resoure-base-info>
    ```

    然后ts中实现函数initDetailData

    ```
    initDetailData(data: any) {
      this.sourceType = data.sub_type || data.subType;
      this.source = data;
    }
    ```

    作用是点击资源名称时，会弹出资源详情抽屉，可以查看总览、副本数据以及任务

    ![](figures/zh-cn_image_0000002446202637.png)

    2. 在app/business/explore/copy-data中新增copy-data-virtualization-demo组件，

    ng g m copy-data-virtualization-demo --routing

    ng g c copy-data-virtualization-demo --module=copy-data-virtualization-demo

    然后在routing module中默认匹配Demo组件

    ![](figures/zh-cn_image_0000002412763970.png)

    将这个module引入copy-virtualization-routing.module.ts中

    ![](figures/zh-cn_image_0000002446083229.png)

    html中使用公用组件

    ![](figures/zh-cn_image_0000002411774510.png)

    ts中定义header和resourceType

    ![](figures/zh-cn_image_0000002446083505.png)

    3. 备份完成后就能在数据利用里看到副本

    ![](figures/zh-cn_image_0000002412604918.png)

### 6.3.2. 控制面插件Demo<a name="ZH-CN_TOPIC_0000002408926450"></a>

1. 公共部分的修改

新增文件集插件应用时，首先需要新增SubTypeEnum，这里以新增VirtualDemo为例。

1.1 在/REST\_API/src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/common/enums/resource\_enum.py文件中，classResourceSubTypeWithOrderEnum\(Enum\)类中新增以下代码:

```
VIRTUAL_DEMO = ("VirtualDemo", 985)
VIRTUAL_DEMO_VM = ("VirtualDemoVm", 986)
```

class ResourceSubTypeEnum\(str, Enum\)类中新增以下代码：

```
VIRTUAL_DEMO = "VirtualDemo"
VIRTUAL_DEMO_VM = "VirtualDemoVm"
```

1.2 在/REST\_API/src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-common/src/main/java/openbackup/system/base/sdk/resource/model/ResourceSubTypeEnum.java文件中，publicenumResourceSubTypeEnum类中新增以下代码：

```
/**
* 虚拟化插件demo
*/
 VIRTUAL_DEMO(985,"VirtualDemo","VirtualDemo"),
 /**
 * 虚拟化插件demovm
 */
 VIRTUAL_DEMO_VM(986,"VirtualDemoVm","VirtualDemo"),
```

1.3 新增高级保护参数，在/REST\_API/src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/protection/object/schemas/extends/params/ 新增文件 virtual\_demo\_ext\_param.py, 如下

![](figures/zh-cn_image_0000002445841345.png)

在src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-framework/pm-access-framework/pm-protection-access-framework/src/main/resources/config/application/agent-application.yaml新增以下类

![](figures/zh-cn_image_0000002445842209.png)

2. VIRTUAL\_DEMO PM插件的实现

虚拟化PM插件demo的代码存放位置为src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-plugins/pm-virtualdemo-protection-plugin

虚拟化PM插件demo的具体实现文件的位置为pm-demo-protection-plugin/src/main/java/openbackup/demo/protection/access/provider/

如图：

![](figures/zh-cn_image_0000002412084112.png)

对于备份流程，需要创建以下几个文件，并对主要的函数进行实现

```
VirtualdemoBackupProvider.java
VirtualdemoEnvironmentProvider.java
VirtualdemoResourceProvider.java
```

VirtualdemoResourceProvider.java

默认资源提供者（DefaultResourceProvider） 的实现类，用于在备份保护系统中管理“虚拟化Demo”类型的资源：

```
public void cleanUnmodifiableFieldsWhenUpdate(ProtectedResource resource) // 清理未更新的资源参数
public boolean supplyDependency(ProtectedResource resource) // 返回是否能提供依赖项
public boolean applicable(ProtectedResource object) // 判断当前资源是否由本 Provider 处理
```

VirtualdemoEnvironmentProvider.java

主要用于主机环境资源与资源接入\(demo中不涉及\)

```
public List<ProtectedResource> scan(ProtectedEnvironment environment) //扫描当前主机所有资源
public void register(ProtectedEnvironment environment) //对环境信息进行检查，该接口用于注册受保护环境，修改受保护环境时对环境信息进行验证
public void validate(ProtectedEnvironment environment) //受保护环境健康状态检查
public boolean applicable(String subtype) //判断当前资源是否由本 Provider 处理
```

VirtualdemoBackupProvider.java

在创建备份任务时，注入一些额外的信息到任务的扩展信息中，为后续流程做准备。

```
public boolean applicable(String subtype) //判断当前资源是否由本 Provider 处理
public BackupTask initialize(BackupTask backupTask) //应用备份拦截器，对备份请求进行拦截，对备份参数信息修改或扩展 
```

3. 编译构建

对于新增PM插件VIRTUAL\_DEMO，需要修改以下工程构建文件（需要根据实际情况修改）

3.1 在pm-virtualdemo-protection文件夹中新增pom.xml文件，可参考pm-cnware-protection对新增的工程文件进行设置:

注意需要设置对应的 artifactId

```
<artifactId>pm-virtualdemo-protection-plugin</artifactId>
```

3.2 在pm-virtualdemo-protection同级的pom.xml文件中新增以下构建依赖:

```
<modules>
    <module>pm-storage-protection-plugin</module>
    <module>pm-ora-vm-protection-plugin</module>
    <module>pm-host-app-backup-plugin</module>
    <module>pm-cloud-protection-plugin</module>
    <module>pm-hadoop-plugins</module>
    <module>pm-database-plugins</module>
    <module>pm-kubernetes-protection-plugin</module>
    <module>pm-fc-protection-plugin</module>
    <module>pm-hcs-protection-plugin</module>
    <module>pm-openstack-plugins</module>
    <module>pm-k8s-csi-protection-plugin</module>
    <module>pm-file-protection-plugins</module>
    <module>pm-agentless-plugins</module>
    <module>pm-cnware-protection-plugin</module>
    <module>pm-aps-protection-plugin</module>
    <module>pm-hyperv-protection-plugin</module>
    <module>pm-dme-protection-plugin</module>
    <module>pm-nutanix-protection-plugin</module>
    <module>pm-virtualdemmo-protection-plugin</module>(新增）
</modules>
```

3.3 修改src\\ProtectManager\\component\\PM\_System\_Base\_Common\_Service\\src\\pm-main-server下的pom.xml，如下

```
……
<dependency>
    <groupId>com.huawei.oceanprotect</groupId>
    <artifactId>pm-cnware-protection-plugin</artifactId>
</dependency>
<dependency>
    <groupId>com.huawei.oceanprotect</groupId>
    <artifactId>pm-virtualdemo-protection-plugin</artifactId> （新增）
    <version>${project.base.version}</version>
</dependency>
<dependency>
    <groupId>com.huawei.oceanprotect</groupId>
    <artifactId>pm-aps-protection-plugin</artifactId>
</dependency>
<dependency>
……
```

### 6.3.3. 虚拟化插件Demo<a name="ZH-CN_TOPIC_0000002408926498"></a>

1. 在新增虚拟化插件应用时，首先需要新增对应应用的引擎，这里以新增应用引擎demo\_engine为例。

引擎代码存放位置为：

src\\AppPlugins\\virtualization\\src\\protect\_engines

新增文件夹demo\_engine，类声明放在demo\_engine.h，对应实现在demo\_engine.cpp

![](figures/zh-cn_image_0000002412469560.png)

demo\_engine类继承自ProtectEngine类，参考5.3.2章节中的介绍，需要实现以下的接口：

![](figures/zh-cn_image_0000002412311556.png)

![](figures/zh-cn_image_0000002412313504.png)

demo\_engine.cpp中，对涉及任务流程的接口进行了简单的实现，其余接口均提供了日志打印，例如：

![](figures/zh-cn_image_0000002445912233.png)

2. 在src\\AppPlugins\\virtualization\\src\\protect\_engines\\engine\_factory\\EngineFactory.cpp的工厂类中，添加对应生成demo\_engine的函数，如下：

![](figures/zh-cn_image_0000002445953745.png)

![](figures/zh-cn_image_0000002412314972.png)

3. 新增对应的卷操作类，这里以新增卷操作demo\_volume为例。

卷操作代码存放位置为：

src\\AppPlugins\\virtualization\\src\\volume\_handlers

新增文件夹demo\_volume，类声明放在DemoVolumeHandler.h，对应实现在DemoVolumeHandler.cpp

![](figures/zh-cn_image_0000002412476592.png)

DemoVolumeHandler类继承自VolumeHandler类，参考5.3.2章节中的介绍，需要实现以下的接口：

![](figures/zh-cn_image_0000002445956661.png)

DemoVolumeHandler.cpp中，对涉及任务流程的接口进行了简单的实现，其余接口均提供了日志打印，例如：

![](figures/zh-cn_image_0000002412478308.png)

4. 编译构建

4.1 在demo\_engine和demo\_volume文件夹下分别新增CMakeLists.txt并编写，例如：

![](figures/zh-cn_image_0000002446052417.png)

![](figures/zh-cn_image_0000002446052581.png)

4.2 修改src\\AppPlugins\\virtualization\\src\\protect\_engines下的CMakeList.txt，如下

```
add_subdirectory(engine_factory)
add_subdirectory(kubernetes)
add_subdirectory(openstack)
add_subdirectory(hcs)
add_subdirectory(cnware)
add_subdirectory(apsara_stack)
add_subdirectory(nutanix)
add_subdirectory(demo_engine) （新增）
```

4.3 修改src\\AppPlugins\\virtualization\\src\\volume\_handlers下的CMakeList.txt，如下

```
add_subdirectory(common)
add_subdirectory(oceanstor)
add_subdirectory(fusionstorage)
add_subdirectory(cloud_volume)
add_subdirectory(demo_volume)（新增）
```

4.4 修改src\\AppPlugins\\virtualization下的CMakeList.txt中的target\_link\_libraries，如下

```
target_link_libraries(virtualization_plugin
    PRIVATE
    security_cbb
    com_obj
    repo_factory_obj
    virtualization_job_factory_obj
    fs_handler_obj
    io_schedulerobj
    jobs_obj
    engine_factory_obj
    volume_common_obj
    oceanstor_obj
    cloud_volume_obj （新增）
    volume_fusionstorage_obj
    aio_datamoverobj
    demo_volume_obj
    thrift_client
    thrift_interface
    utils
    rpc
    kubernetes_engine
    curl_http_util
    hcs_engine
    openstack_engine
    cnware_engine
    apsara_stack_engine
    nutanix_engine
    demo_engine （新增）
    ……
```

