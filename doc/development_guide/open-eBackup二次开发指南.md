# 1. 简介
## 1.1. 目的<a name="ZH-CN_TOPIC_0000002402754645"></a>

本文指导用户如何基于open-eBackup开源备份软件进行二次开发，其中包括：界面（GUI）、DataProtect Engine和ProtectAgent以及插件开发等部分。

## 1.2. 适用范围<a name="ZH-CN_TOPIC_0000002402914481"></a>

适用于企业或个人计划基于open-eBackup开源备份软件进行二次开发，扩展应用备份生态。

## 1.3. 软件架构介绍<a name="ZH-CN_TOPIC_0000002369154914"></a>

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

## 1.4. 二次开发步骤介绍<a name="ZH-CN_TOPIC_0000002369314770"></a>

**图 1**  二次开发流程<a name="fig1993617355158"></a>  

![](figures/zh-cn_image_0000002408136316.png)

1.  界面插件开发，新增应用备份时，需要在界面上新增入口。
2.  控制面插件开发，新增应用备份时，需要在控制面新增插件，对界面参数的校验和控制逻辑的开发。
3.  数据面插件开发，新增应用备份时，需要在Agent侧新增插件，实现备份、恢复业务逻辑。

# 2. 界面开发指南<a name="ZH-CN_TOPIC_0000002402754657"></a>

## 2.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002402755889"></a>

GUI入口文件为index.html，html中渲染根组件app.component，根组件主要负责一些全局功能。

![](figures/zh-cn_image_0000002383486930.png)

功能页面都在console/src/app/business文件夹下，按照功能模块进行划分。

![](figures/zh-cn_image_0000002383521188.png)

国际化文件在src/assets/i18n中，代码中使用I18NService.get\('labelKey'\)实现中英文映射。

![](figures/zh-cn_image_0000002427675349.png)

GUI中添加一个应用时需要修改的文件比较多，首先需要做的是将新应用加入到下面几个全局配置文件中。

**protection.const.ts**

|文件名称|参数位置|参数结构|文件所在位置|作用|
|--|--|--|--|--|
|protection.const.ts|ApplicationTypeResourceTypeResourceSetTypeAPP_HOST_ICONS|APP_HOST_ICONS = {id: string,label: string}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/protection.const.ts|资源大类配置文件，记录应用枚举。|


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

|文件名称|参数位置|参数结构|文件所在位置|作用|
|--|--|--|--|--|
|data-map.config.ts|Resource_TypeJob_Target_TypeGlobal_Search_Resource_TypeApplication_Type|{value: stringlabel: string}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/data-map.config.ts|全局映射文件，记录着整个项目所有的枚举值。用于任务类型映射、资源类型映射等。会细分到一个资源类下面所有的资源类型。|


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

|文件名称|参数位置|参数结构|文件所在位置|作用|
|--|--|--|--|--|
|protect-config.ts|PROTECTION_CONFIG|{[key:string]:{steps: {component}[]}}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/protect-config.ts|资源类型和保护组件的映射，框架会根据应用类型找到对应的保护组件进行调用。|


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

![](figures/zh-cn_image_0000002428467557.png)

**permission.const.ts**

|文件名称|参数位置|参数结构|文件所在位置|作用|
|--|--|--|--|--|
|permission.const.ts|RouterUrlURL_PERMISSION|Type = string|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/permission.const.ts|路由映射文件，可以对不同的角色配置不同的权限。|


```
ProtectionFileService = '/protection/file-service', // 保护->文件系统
ProtectionHostAppFilesetTemplate = '/protection/file-service/fileset-template', // 保护->文件系统->文件集

ExploreCopyDataFileService = '/explore/copy-data/file-service', // 数据利用->文件系统
ExploreCopyDataFileset = '/explore/copy-data/file-service/fileset', // 数据利用->文件系统->文件集
ExploreLiveMountApplicationFileset = '/explore/live-mounts/application/fileset',// 数据利用->即时挂载->文件集
```

**resource-catalogs.const.ts**

|文件名称|参数位置|参数结构|文件所在位置|作用|
|--|--|--|--|--|
|resource-catalogs.const.ts|RESOURCE_CATALOGS|{catalog_name: string,show: boolean}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/consts/resource-catalogs.const.ts|资源目录，记录资源大类下的所有子资源，控制应用是否在页面上展示。|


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

|文件名称|参数位置|参数结构|文件所在位置|作用|
|--|--|--|--|--|
|app-utils.service.ts|getApplicationConfig|{id: string; // 应用idslaId: ApplicationType; // sla idkey: (string)[];// 应用下拥有的资源子类hide: boolean;// 是否展示应用label: any; // 应用展示在界面的名称prefix: string; // 应用图标内容color: string; // 应用图标颜色protected_count: number; // 应用下被保护的资源总数count: number; // 应用下的资源总数protectionUrl: RouterUrl; // 保护路由copyUrl: RouterUrl; // 备份副本路由resourceSetType: ResourceSetType; // RBAC资源集资源大类resType: string; // RBAC资源集资源子类tabs?:({ resType: string; label: string})[] // RBAC资源集应用tabjobTargetType: (string)[]; // 应用下能触发任务的资源类型}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/services/app-utils.service.ts|记录着应用的全局数据，例如资源总数、被保护总数，资源下拥有的子类等信息。|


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

## 2.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002369156158"></a>




### 2.2.1. 资源接入<a name="ZH-CN_TOPIC_0000002371549454"></a>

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
          activeIndex: DataMap.Resource_Type.fileset.value,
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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|RegisterService.register|interfaceRegisterParams{  subType:any; // 资源类型  component:any; // 注册组件，里面实现表单功能  refreshData:()=> any; // 注册完成后刷新数据  refreshDetail:(item)=> any; // 注册完成后刷新资源资源详情  rowData?:any; // 修改资源时，传入数据}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/services/register.service.ts|以抽屉的方式打开传入的注册组件，然后调用组件内的onOK函数。|
|ProtectedEnvironmentApiService.RegisterProtectedEnviroment|interfaceAuthentication{  /***使用用户名密码认证时该字段填用户名，使用AK/SK认证时该字段填充AK*/  authKey?:string;  /***使用用户名密码认证时该字段填密码，使用AK/SK认证时该字段填充SK*/  authPwd?:string;  /***认证扩展信息，使用其他方式认证时，认证信息放在扩展该字段里。*/  extendInfo?:{[key:string]:string};}interfaceRegisterProtectedEnvironmentRequest{  /***环境认证信息   */  auth?:Authentication;  /***依赖参数，依赖其他资源   */  dependencies?:{[key:string]:Array<{}>};  /***环境的IP地址或域名   */  endpoint?:string;  /***环境扩展参数，存放不同环境的自定义扩展属性。*/  extendInfo?:{[key:string]:string};  /***受保护环境名称   */  name:string;  /***环境的操作系统   */  osType?:string;  /***环境的密码   */  password?:string;  /***环境的接入端口   */  port?:number;  /***自动扫描时间间隔，单位是秒   */  scanInterval?:number;  /***环境的子类型   */  subType:string;  /***环境的类型   */  type:string;  /***环境的用户名   */  username?:string;  /***环境的版本   */  version?:string;}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/protected-environment-api.service.ts|注册受保护的环境，修改保护环境时调用ProtectedEnvironmentApiService.UpdateProtectedEnvironment，传递被修改资源uuid|
|ProtectedResourceApiService.CreateResource|interfaceAuthentication{  /***使用用户名密码认证时该字段填用户名，使用AK/SK认证时该字段填充AK*/  authKey?:string;  /***使用用户名密码认证时该字段填密码，使用AK/SK认证时该字段填充SK*/  authPwd?:string;  /***认证扩展信息，使用其他方式认证时，认证信息放在扩展该字段里。*/  extendInfo?:{[key:string]:string};}interfaceProtectedResourceRequest{  auth?:Authentication;  /***证书文件的文本内容内容   */  certContent?:string;  /***资源扩展属性   */  extendInfo?:{[key:string]:string};  /***资源名称   */  name:string;  /***父资源ID*/  parentUuid:string;  /***资源路径   */  path?:string;  /***资源子类型   */  subType:string;  /***资源主类型   */  type:string;  /***资源uuid*/  uuid?:string;  /***资源的版本   */  version?:string;}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/protected-resource-api.service.ts|创建资源，修改资源时调用ProtectedResourceApiService.UpdateResource，传递被修改资源uuid和要更新的内容key-value映射。|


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

### 2.2.2. 备份<a name="ZH-CN_TOPIC_0000002371389574"></a>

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

    ![](figures/zh-cn_image_0000002430103061.png)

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

    ![](figures/zh-cn_image_0000002430288797.png)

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

    ![](figures/zh-cn_image_0000002430221149.png)

**表 1** **保护接口介绍**

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|projectedObjectApiService.batchCreateV1ProtectedObjectsBatchPost|{  /***扩展属性   */  ext_parameters?:BaseExtParam;  /***绑定SLA成功后执行的操作   */  post_action?:ProtectPostAction;  /***保护的资源列表   */  resources:Array<ProtectResource>;  /***关联的SLA ID*/  sla_id:string;}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/projected-object-api.service.ts|调用PM接口下发保护任务|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|TakeManualBackupService.execute|{  sla_id:string;// SLA id  proxy_id?:string;// 代理id  host_ip?:string; // ip  resource_id:string;// 资源id  resource_type:string; // 资源类型}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/services/take-manual-backup.service.ts|调用TakeManualBackupComponent组件中的onOK函数，调用接口下发备份任务。|
|projectedObjectApiService.manualBackupV1ProtectedObjectsResourceIdActionBackupPost|{  /***保护对象资源ID*/  resourceId:string;  body:{    /***备份动作     */    action:PolicyActionEnum;    /***副本名     */    copy_name?:string;    /***绑定SLA的ID*/    sla_id:string;  };}typePolicyActionEnum =  'full'|  'log'|  'cumulative_increment'|  'difference_increment'|  'replication'|  'archiving';|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/api/services/projected-object-api.service.ts|调用PM接口下发备份任务|


```
{ // 资源备份参数
  "copy_name": "backup_1755159447512",
  "action": "full",
  "sla_id": "e48024b2-0a8b-41b5-9580-516a4844c6db"
}
```

### 2.2.3. 恢复<a name="ZH-CN_TOPIC_0000002408117094"></a>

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

    ![](figures/zh-cn_image_0000002442035085.png)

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

    ![](figures/zh-cn_image_0000002408435918.png)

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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|RestoreV2Service.CreateRestoreTask|{  /***恢复时保护代理的ID列表   */  agents?:Array<string>;  /***副本ID*/  copyId:string;  /***恢复参数，以key/value键值对存放   */  extendInfo?:{};  /***恢复时对某些要恢复的对象进行过滤，比如：   *比如根据一定的过滤规则只恢复某些类型文件或目录   */  filters?:Array<Filter>;  /***恢复方式   * CR：普通恢复   * IR：即时恢复   * FLR：细粒度恢复（文件级恢复）   */  restoreType:'CR'|'IR'|'FLR';  /***恢复任务脚本配置，需要agent框架来执行的脚本，应该设置到此参数中   */  scripts?:TaskScript;  /***恢复子对象列表，细粒度恢复时指定要具体恢复的子对象，如   *恢复子对象列表，细粒度恢复时指定要具体恢复的子对象，如：   * 1、文件系统恢复时可以指定只恢复哪些目录   * 2、虚拟机恢复时指定恢复哪些磁盘   * 3、数据库实例恢复时指定恢复实例下的某个数据库   */  subObjects?:Array<string>;  /***恢复的目标环境的ID*/  targetEnv:string;  /***恢复的目标位置，original -原位置，new -新位置, native-恢复到A8000本机   */  targetLocation:'original'|'new'|'native';  /***恢复的目标对象ID，如：   * 1、虚拟机恢复时可以目标主机或集群的ID，或虚拟机ID* 2、文件系统恢复时，为目标的目录地址   * 3、数据库恢复时为目标实例ID*/  targetObject:string;}|src/ProtectManager/component/PM_GUI/src/service/console/src/app/shared/services/take-manual-backup.service.ts|调用TakeManualBackupComponent组件中的onOK函数，调用接口下发备份任务。|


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

## 2.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002402915733"></a>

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

## 2.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002369316010"></a>

```
npm run open-build 执行打包
执行编译时之前修改的angular.json需要还原
```

# 3. 控制面开发指南<a name="ZH-CN_TOPIC_0000002402914485"></a>





## 3.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002370176094"></a>

java 部分

![](figures/zh-cn_image_0000002407762068.png)

```
pm-common: 公共的API、工具类、常量 
pm-framework:  通用框架，影响多个特性。备份恢复需要实现的接口在pm-access-provider-sdk里。 
pm-main-server: 启动模块 
pm-plugin: 插件模块 新增插件写在这里
```

Python部分

![](figures/zh-cn_image_0000002407766808.png)

## 3.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002370016210"></a>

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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|register|ProtectedEnvironment env：待注册的环境，包括用户名、密码、环境名称、端口等环境参数。openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment|openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#register|环境注册接口，插件实现该接口，验证环境是否可联通、登录|
|scan|输入参数：ProtectedEnvironment env：待资源扫描的环境，包括用户名、密码、环境名称、端口等环境参数。对于数据库来说，环境就是数据库主机，对于VMware虚拟机来说，环境是是ESXi server或vecntet。环境是特殊的资源openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment输出参数：List<ProtectedResource>：本环境中与该应用相关的所有资源列表，插件实现可以返回继承ProtectedResource的子类openbackup.data.protection.access.provider.sdk.resource.ProtectedResource|openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#validate|资源扫描接口，插件实现该接口，上报本环境中的资源列表|
|validate|ProtectedEnvironment env：待验证的环境，包括用户名、密码、环境名称、端口等环境参数。openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment|openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#validate|环境验证接口，插件实现该接口，验证环境的连通性和输入的环境参数是否合法，用于healthcheck|
|remove|ProtectedResource resource：待删除的资源openbackup.data.protection.access.provider.sdk.resource.ProtectedResource|openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider#remove|资源删除接口，插件可选实现该接口，处理资源在数据库删除时相关的特殊逻辑|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|initialize|输入参数：BackupTask task：待执行的备份任务openbackup.data.protection.access.provider.sdk.backup.v2.BackupTask输出参数：BackupTask task：待执行的备份任务|openbackup.data.protection.access.provider.sdk.backup.v2.BackupInterceptorProvider#initialize|初始化备份任务接口，插件可选实现该接口，在任务执行之前1. 检查备份参数2. 填充备份需要的必要参数，比如备份客户端、备份节点、sla信息等|
|finalize|PostBackupTask task：后处理的备份任务openbackup.data.protection.access.provider.sdk.backup.v2.PostBackupTask|openbackup.data.protection.access.provider.sdk.backup.v2.BackupInterceptorProvider#finalize|后处理备份任务接口，插件可选实现该接口，在任务成功或失败之后进行一些必要的处理|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|initialize|输入参数：RestoreTask task：待执行的恢复任务openbackup.data.protection.access.provider.sdk.restore.v2.RestoreTask输出参数：RestoreTask task：待执行的恢复任务|openbackup.data.protection.access.provider.sdk.restore.v2.RestoreInterceptorProvider#initialize|初始化恢复任务接口，插件必选实现该接口，在任务执行之前1. 检查副本恢复的参数，如待恢复节点版本校验2. 填充恢复所需要的必要参数，比如待恢复节点、设置恢复速度|
|finalize|输入参数：PostRestoreTask task：后处理的恢复任务输入参数：如果有错，抛出异常|openbackup.data.protection.access.provider.sdk.restore.v2.RestoreInterceptorProvider#finalize|后处理恢复任务接口，插件可选实现该接口，在任务成功或失败之后进行一些必要的处理|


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

## 3.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002403695949"></a>

idea

pycharm

**在IDEA或PyCharm中git代码遇到超长文件名的问题**

```
git config --global core.longpaths true
```

## 3.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002403615813"></a>

本地maven仓配置

打开maven settings文件，添加如下localRepository和mirror配置，路径替换为本地maven仓路径，将open-eBackup-bin/ProtectManager/PM\_MAVEN.tar.gz 解压到本地maven仓

![](figures/zh-cn_image_0000002415742865.png)

切到src/ProtectManager/component/PM\_Boot\_Dependencies，执行maven install安装依赖

去到新增应用下执行maven install，最后到pm-main-server下执行maven install 可得pm-main-server.jar

# 4. Agent开发指南<a name="ZH-CN_TOPIC_0000002370040390"></a>

备份客户端插件化框架层包含了Agent模块和基础插件框架模块

Agent模块：客户端信息管理，任务和请求下发等；

基础插件框架：定义了一套插件的通用接口，具体的操作需要由各个插件自行实现；各个插件实现实现了具体的功能；

Agent跟备份服务端通过rest进行通信；

Agent跟基础插件框架通过thrift通信，定义了一套thrift通信的函数；

![](figures/zh-cn_image_0000002396264478.png)





## 4.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002370042866"></a>

4.1.1 Agent代码结构介绍

4.1.1.1 一层目录

![](figures/zh-cn_image_0000002419781353.png)

**表 1**  Agent一层目录介绍

|路径|说明|
|--|--|
|bin|存放一些脚本，主要用于客户端安装、升级等客户端操作，以及备份过程中依赖的脚本。|
|build|存放构建客户端Agent包的脚本，主要是Agent在linux编译打包、windows下编译打包、aix下编译打包等。|
|ci|自动化构建工程入口脚本，下层调用build目录内的脚本来编译出Agent包；以及最终生成备份客户端软件包|
|conf|存放一些Agent的配置文件|
|open_src|存放依赖的其他开源三方|
|src|C++源码|
|vsprj|windows工程文件|


Agent源码目录介绍

![](figures/zh-cn_image_0000002386318976.png)

Agent C++源码路径介绍

|路径|说明|
|--|--|
|agent|主函数以及模块入口|
|alarm|发送告警的能力|
|common|公共使用的一些变量和函数|
|host|客户端在线信息展示|
|message|rest，dpp等消息通信框架|
|pluginfx|插件管理，包括插件拉起，插件通信，插件资源配置等|
|plugins|Agent提供的服务组件，客户端修改，备份任务处理的入口|
|rootexec|Agent提权执行的一些能力|
|servicecenter|提供挂载能力，为插件提供存储仓库|
|taskmanager|任务管理模块，Agent任务定义，生成与管理|
|tools|提供一些工具，如进程监控工具monitor，提供一些内部处理的工具agentcli等|


4.1.2  基础插件框架介绍

Agent跟插件通信是通过thrift消息来进行的，定义了一套thrift通信接口；详情请关注src/framework/thrift\_files路径下的thrift文件

**表 2**  Agent与插件的thrift服务

|服务|定义文件|调用者|执行者|说明|
|--|--|--|--|--|
|RegisterPluginService|ApplicationProtectFramework.thrift|插件|Agent|注册插件：插件启动时，上报自己的进程和监听端口信息给Agent，Agent将对插件插件进行管控|
|ShareResource|ApplicationProtectFramework.thrift|插件|Agent|共享资源管理：支持插件在服务端创建一个共享资源以及加锁访问，不同客户端间协调控制|
|JobService|ApplicationProtectFramework.thrift|插件|Agent|任务服务：提供添加任务，上报任务详情，上报副本，查询副本等相关接口|
|PluginService|ApplicationProtectPlugin.thrift|Agent|插件|插件管理：查询插件，判断插件是否正常服务|
|ApplicationService|ApplicationProtectPlugin.thrift|Agent|插件|资源注册：发现资源，连接资源，查询资源详情等接口|
|ProtectService|ApplicationProtectPlugin.thrift|Agent|插件|任务服务|


从上面的表格中可以看出来，插件需要实现PluginService，ApplicationService，ProtectService的功能；Agent会调用这些接口来下发注册、备份任务等。

同时Agent也提供了一些接口供插件调用；

下面我们将基于当前的几个插件的实现来做介绍。

4.1.2.1 资源注册

基础插件框架资源注册调用类图

![](figures/zh-cn_image_0000002394213150.png)

对于ApplicationService和ProtectService中部分接口，基础插件框架通过dlsym函数从新增插件so中调用对应的具体实现。

文件集的FilePlugin.h和FilePlugin.cpp里对下面的接口进行了定义和实现，代码路径：src/AppPlugins/file/src/job/FilePlugin.cpp

4.1.2.2 任务相关

基础插件框架任务类图

![](figures/zh-cn_image_0000002429403665.png)

对于ProtectService中任务相关接口，基础插件框架定义了任务工厂基类JobFactoryBase和任务基类BasicJob；

各插件需实现自己的工厂和任务，基础插件框架将会通过工厂创建出任务，然后创建一个线程来执行任务，并将任务放到任务管理器来进行管理。

4.1.2.3 基础插件框架源码介绍

![](figures/zh-cn_image_0000002427691009.png)

Agent C++源码路径介绍

|路径|说明|
|--|--|
|client|插件作为客户端访问的Agent提供的接口：RegisterPluginService，JobService，ShareResource，SecurityService，FrameworkService|
|job|任务基类|
|job_mgr|任务管理器|
|lib_mgr|动态库加载器|
|rpc|thrift框架|
|server|插件实现的服务（提供给Agent调用）：PluginService，ApplicationService，ProtectService|
|startup|插件主函数任务，生成可执行二进制文件|
|utils|定义了一些常用的函数|


4.1.2.4 Agent与插件包结构介绍

备份客户端最终会被解压安装为一个DataBackup目录，/opt是默认的安装路径（安装路径可以指定）；

![](figures/zh-cn_image_0000002395459042.png)

ProtectClient路径下存放了客户端操作的入口脚本，可对备份客户端进行升级卸载以及进程启动和停止等操作

ProtectClient-E路径下是Agent的安装目录；

Plugins下面是插件的安装目录，包含有插件的安装、启动、停止、卸载脚本，Agent将会调用这些脚本；

Agent启动后，会读取各插件属性信息文件plugin\_attribute\_1.0.0.json；当有某个应用的消息从备份服务端过来时，Agent将会通过应用找到对应的插件，若插件未注册，则通过start脚本将插件拉起

![](figures/zh-cn_image_0000002428928641.png)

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

![](figures/zh-cn_image_0000002395670584.png)

可执行二进制文件中，对这几个参数进行解析

![](figures/zh-cn_image_0000002407751528.png)

函数InitApp中会调用具体插件实现的AppInit函数，参考FilePlugin.h和FilePlugin.cpp文件中AppInit的实现

![](figures/zh-cn_image_0000002441311241.png)

启动任务管理器

![](figures/zh-cn_image_0000002429383913.png)

启动thrift服务：找到一个可用的端口进行监听，并向Agent发起注册；

![](figures/zh-cn_image_0000002429384109.png)

4.1.2.6 新增一个插件包

插件包打入客户端包

在pack\_final\_agent.sh文件的PreparePlugins函数中，将插件包放到了客户端包路径下

![](figures/zh-cn_image_0000002407590568.png)

插件包下载

在src/ProtectAgent/component/protectagent/protectagent/Agent/ci/PackingRules路径下，定义了下载对应操作系统包需要执行的操作

若选定linux下安装文件集插件，下载包的逻辑是找到linux目录，执行FilePlugin.conf的操作，再执行客户端下载的公共操作

![](figures/zh-cn_image_0000002429396153.png)

在FilePlugin.conf里提供拷贝文件集插件的操作

![](figures/zh-cn_image_0000002429281381.png)

在common.conf里提供了打客户端下载包的通用操作

![](figures/zh-cn_image_0000002395882514.png)

4.1.2.7 总结：

当需要新增一个插件时，需要

（1）定义实现资源注册的接口，实现部分任务接口等，参考4.2.2.1；

（2）定义实现一个任务工厂和备份恢复等任务，以及前置、分解、执行、后置等函数接口，参考4.2.2.2；

（3）实现安装、卸载、启动、停止等脚本，做好插件配置文件plugin\_attribute\_1.0.0.json，准备好插件目录和so，参考4.2.2.4；

（4）实现主函数处理逻辑依赖的AppInit函数，打出so包，参考4.2.2.5；

（5）打插件包，并添加插件包到客户端包，以及定义下载插件包的指令，参考4.2.2.6；

文件集定义和实现的接口示例

![](figures/zh-cn_image_0000002407590160.png)

## 4.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002403642437"></a>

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

![](figures/zh-cn_image_0000002407265804.png)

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

![](figures/zh-cn_image_0000002440904853.png)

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

![](figures/zh-cn_image_0000002407264276.png)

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

![](figures/zh-cn_image_0000002407264304.png)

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

![](figures/zh-cn_image_0000002440904445.png)

## 4.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002370202758"></a>

Visual studio

## 4.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002403722581"></a>

# 5. 生态插件开发指南<a name="ZH-CN_TOPIC_0000002369154918"></a>




## 5.1. 文件集<a name="ZH-CN_TOPIC_0000002370200266"></a>





### 5.1.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002403695953"></a>

![](figures/zh-cn_image_0000002384611026.png)

### 5.1.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002370176102"></a>

资源接入

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|ListApplicationResourceV2|ResourceResultByPage&  returnValueconst ListResourceRequest& request|src/AppPlugins/file/src/job/FilePlugin.cpp|获取环境中的资源，例如目录和文件|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|CommonJobFactory()||src/AppPlugins/file/src/job/CommonJobFactory.cpp|将成员函数绑定到 CommonJobFactory 的实例上，使对应的插件服务成为可调用的对象|
|JobFactoryBase* CreateFactory()||src/AppPlugins/file/src/job/FilePlugin.cpp|创建插件工厂对象|
|CheckBackupJobType|ActionResult& returnValue,const AppProtect::BackupJob& job|src/AppPlugins/file/src/job/FilePlugin.cpp|检查任务类型，增量备份或者全量备份|
|AllowBackupInLocalNode|ActionResult& returnValue,const AppProtect::BackupJob& job|src/AppPlugins/file/src/job/FilePlugin.cpp|插件是否可以执行备份任务|
|AllowBackupSubJobInLocalNode|ActionResult& returnValue,const AppProtect::BackupJob& jobconst AppProtect::SubJob& subJob|src/AppPlugins/file/src/job/FilePlugin.cpp|插件是否可以执行备份子任务|


恢复

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|CommonJobFactory()||src/AppPlugins/file/src/job/CommonJobFactory.cpp|将成员函数绑定到 CommonJobFactory 的实例上，使对应的插件服务成为可调用的对象|
|JobFactoryBase* CreateFactory()||src/AppPlugins/file/src/job/FilePlugin.cpp|创建工厂实例|
|AllowRestoreInLocalNode|ActionResult& returnValue,const AppProtect::BackupJob& job|src/AppPlugins/file/src/job/FilePlugin.cpp|插件是否可以执行恢复任务|
|AllowRestoreSubJobInLocalNode|ActionResult& returnValue,const AppProtect::BackupJob& jobconst AppProtect::SubJob& subJob|src/AppPlugins/file/src/job/FilePlugin.cpp|插件是否可以执行恢复子任务|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|PrerequisiteJob||src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp|执行前置任务，例如打快照等|
|GenerateSubJob||src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp|生成子任务，调用scanner对保护路径进行扫描|
|ExecuteSubJob||src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp|执行子任务，进行备份|
|PostJob||src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp|执行后置任务，清理残留|
|CheckBackupJobType||src/AppPlugins/file/src/file_service/host_backup/HostBackup.cpp|检查任务类型，检查是否需要增量转全量|


### 5.1.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002403615817"></a>

Windows: Visual studio

Linux: VScode等文本编辑器

### 5.1.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002370016214"></a>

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

## 5.2. 数据库<a name="ZH-CN_TOPIC_0000002403639961"></a>

数据库代码整体调用链如下图所示

**图 1**  数据库调用链<a name="fig548141612397"></a>  
![](figures/数据库调用链.png "数据库调用链")





### 5.2.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002403720101"></a>

数据库插件源码放置在/code/src/AppPlugins/database/applications目录下，主要涉及目录：conf、具体数据库插件代码目录

-   conf：对接数据库框架，主要定义了主要接口对应的执行脚本的路径和参数信息
-   其他目录：数据库插件具体代码实现

具体代码结构如下所示

![](figures/zh-cn_image_0000002383472322.png)

### 5.2.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002370040394"></a>

数据库框架接收来自Agent的任务请求后，根据配置文件（conf文件）中预先定义的接口与Python脚本之间的映射关系，定位到对应的脚本，并调用该脚本进行执行。

插件流程图

![](figures/zh-cn_image_0000002385226722.png)

资源接入

**表 1**  配置文件

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|CheckApplication|"CheckApplication": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py CheckApplication","progress": ""}}|\open-eBackup\src\AppPlugins\database\applications\conf|检查数据库连通性接口|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|QueryCluster|"QueryCluster": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py QueryCluster","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|查询项目版本|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|ListApplicationResourceV2|"ListApplicationResourceV2": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py ListApplicationResourceV2","progress": ""}}|\open-eBackup\src\AppPlugins\database\applications\conf|资源扫描接口，可以返回另外的资源信息|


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

 备份

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|AllowBackupInLocalNode|"AllowBackupInLocalNode": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py AllowBackupInLocalNode","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|判断是否允许本地运行|
|AllowBackupSubJobInLocalNode|"AllowBackupSubJobInLocalNode": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py AllowBackupSubJobInLocalNode","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|判断是否允许本地运行|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|CheckBackupJobType|"CheckBackupJobType": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py CheckBackupJobType","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|检查增量备份是否转全量|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|BackupPrerequisite|"BackupPrerequisite": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py BackupPrerequisite","progress": "tpops/gaussdb/tpops_gaussdb.py BackupPrerequisiteProgress"}},|\open-eBackup\src\AppPlugins\database\applications\conf|备份前置任务, 主任务执行|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|BackupGenSubJob|"BackupGenSubJob": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py BackupGenSubJob","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|生成备份所需要完成的子任务，如切换备份介质、指定备份工具等等|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|Backup|"Backup": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py Backup","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|生成备份所需要完成的子任务，如切换备份介质、指定备份工具、备份等等|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|BackupPostJob|"BackupPostJob": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py BackupPostJob","progress": "tpops/gaussdb/tpops_gaussdb.py BackupPostJobProgress"}}|\open-eBackup\src\AppPlugins\database\applications\conf|备份后置任务，|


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

恢复

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|AllowRestoreInLocalNode|"AllowRestoreInLocalNode": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py AllowRestoreInLocalNode","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|检查是否允许本地运行|
|AllowRestoreSubJobInLocalNode|"AllowRestoreSubJobInLocalNode": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py AllowRestoreSubJobInLocalNode","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|检查是否允许本地运行|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|RestorePrerequisite|"RestorePrerequisite": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py RestorePrerequisite","progress": "tpops/gaussdb/tpops_gaussdb.py RestorePrerequisiteProgress"}},|\open-eBackup\src\AppPlugins\database\applications\conf|恢复前置任务, 主任务执行|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|RestoreGenSubJob|"RestoreGenSubJob": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py RestoreGenSubJob","progress": ""}}|\open-eBackup\src\AppPlugins\database\applications\conf|生成恢复所需要完成的子任务，如切换备份介质、指定备份工具、备份等等|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|Restore|"Restore": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py Restore","progress": ""}},|\open-eBackup\src\AppPlugins\database\applications\conf|恢复任务|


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

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|RestorePostJob|"RestorePostJob": {"linux": {"action": "tpops/gaussdb/tpops_gaussdb.py RestorePostJob","progress": "tpops/gaussdb/tpops_gaussdb.py RestorePostJobProgress"}},|\open-eBackup\src\AppPlugins\database\applications\conf|恢复后置任务|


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

### 5.2.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002403640473"></a>

python代码通过pycharm工具开发

### 5.2.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002403720613"></a>

由于数据库使用python开发，不涉及编译流程。

## 5.3. 虚拟化<a name="ZH-CN_TOPIC_0000002370200270"></a>





### 5.3.1. 代码结构介绍<a name="ZH-CN_TOPIC_0000002370202646"></a>

![](figures/zh-cn_image_0000002381840720.png)

虚拟化插件各目录说明

|目录|说明|
|--|--|
|virtualization\src\common\cert_mgr|证书管理，一般不修改。|
|virtualization\src\common\checkpoint|检查点目录文件管理，一般不修改。|
|virtualization\src\common\client|RESTAPI客户端，一般不修改。|
|virtualization\src\common\execute_python|Python执行器，一般不修改。|
|virtualization\src\common\client|HTTP客户端，一般不修改。|
|virtualization\src\common\login_host|SSH客户端，一般不修改。|
|virtualization\src\common\model|请求体基类，一般不修改。|
|virtualization\src\common\openstorage_api_client|openstorage API 客户端，一般不修改。|
|virtualization\src\common\sha256|sha256计算工具，一般不修改。|
|virtualization\src\common\token_mgr|令牌管理，一般不修改。|
|virtualization\src\common\utils|通用工具类，一般不修改。|
|virtualization\src\common\uuid|通用唯一标识符生成器，一般不修改|
|virtualization\src\job_controller\aio_datamover|异步数据迁移，一般不修改|
|virtualization\src\job_controller\factory|任务工厂，生成不同的任务|
|virtualization\src\job_controller\io_scheduler|io调度器。|
|virtualization\src\job_controller\jobs|不同任务的处理流程，主要有备份、恢复、副本删除、即时挂载、副本校验。|
|virtualization\src\job_controller\manager|任务管理器，主要用于终止任务|
|virtualization\src\protect_engines|数据保护引擎，不同的应用对应一个专有的引擎|
|virtualization\src\repository_handlers|存储仓句柄类，目前有Meta仓，Cache仓，data仓|
|virtualization\src\volume_handlers|卷句柄类，不同的卷对应不同的操作句柄|


### 5.3.2. 开发接口介绍<a name="ZH-CN_TOPIC_0000002403722473"></a>

虚拟化插件任务执行流程

|接口名称|参数|接口所在文件|接口作用说明|
|--|--|--|--|
|PrerequisiteJob||src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h|执行前置任务，例如打快照等|
|GenerateSubJob||src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h|生成子任务，每个卷对应一个子任务|
|ExecuteSubJob||src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h|执行子任务，进行备份|
|PostJob||src\AppPlugins\virtualization\src\job_controller\jobs\backup\BackupJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\restore\RestoreJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\delcopy\DelCopyJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\livemount\LivemountJob.hsrc\AppPlugins\virtualization\src\job_controller\jobs\verify\VerifyJob.h|执行后置任务，清理残留|


任务流程会根据任务类型创建不同的应用引擎并调用相应的引擎接口

5.3.2.1 资源接入

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|ListApplicationResource|std::vector<ApplicationResource>& returnValueconst ApplicationEnvironment& appEnvconst Application& applicationconst ApplicationResource& parentResource|returnValue：[OUT] 资源列表appEnv：[IN] 受保护对象所在环境application：[IN] 受保护对象信息parentResource：[IN] 父资源信息||src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|资源扫描老版（同步，已停止使用）|


```
void CNwareProtectEngine::ListApplicationResource(std::vector<ApplicationResource>& returnValue,
    const ApplicationEnvironment& appEnv, const Application& application, const ApplicationResource& parentResource)
{
    return;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|ListApplicationResourceV2|ResourceResultByPage &pageconst ListResourceRequest &request|page：[OUT]分页结果request：[IN]资源扫描请求||src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|资源扫描新版（异步）|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|DiscoverHostCluster|ApplicationEnvironment& returnEnvconst ApplicationEnvironment& appEnv|returnEnv：[OUT] 远程主机列表,不存在时应用程序列表为空appEnv：[IN] 作为群集成员的应用程序环境信息||src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|查询主机集群信息|


```
void CNwareProtectEngine::DiscoverHostCluster(ApplicationEnvironment& returnEnv,
    const ApplicationEnvironment& appEnv)
{
    return;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|DiscoverAppCluster|ApplicationEnvironment& returnEnvconst ApplicationEnvironment& appEnvconst Application& application|returnEnv：[OUT] 远程主机列表,不存在时应用程序列表为空appEnv：[IN] 作为群集成员的应用程序环境信息application：[IN] 应用信息||src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|查询应用集群信息|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|DiscoverApplications|std::vector<Application>& returnValueconst std::string& appType|returnValue：[OUT]应用列表appType：[IN] 应用的类型||src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|应用发现|


```
void CNwareProtectEngine::DiscoverApplications(std::vector<Application>& returnValue, const std::string& appType)
{
    return;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CheckApplication|ActionResult& returnValueconst ApplicationEnvironment& appEnvconst Application& application|returnValue：[OUT] 0 成功，其他失败appEnv：[IN] 受保护对象所在环境application：[IN] 受保护对象信息||src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|连通性校验|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|AllowBackupInLocalNode|const AppProtect::BackupJob &jobint32_t &errorCode|job：[IN]主任务参数errorCode：[OUT]错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|节点是否可执行当前备份任务|


```
int32_t CNwareProtectEngine::AllowBackupInLocalNode(const AppProtect::BackupJob &job, int32_t &errorCode)
{
    return CheckProtectEnvConn(job.protectEnv, job.protectObject.id, errorCode);
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|AllowBackupSubJobInLocalNode|const AppProtect::BackupJob& jobconst AppProtect::SubJob& subJob int32_t &errorCode|job：[IN]主任务参数subJob：[IN]子任务参数errorCode：[OUT]错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|节点是否可执行当前备份子任务|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CheckBackupJobType|const JobTypeParam &jobTypeParambool &checkRet|jobTypeParam：[IN]任务参数，快照信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|检查备份类型|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CheckBeforeBackup|||0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|备份前检查|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CreateSnapshot|SnapshotInfo& snapshotstd::string& errCode|snapshot：[OUT]产生的快照信息errCode: 错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|创建生产端快照|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|DeleteSnapshot|const SnapshotInfo& snapshot|snapshot：[IN]要删除的快照信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|刪除生产端快照|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|QuerySnapshotExists|SnapshotInfo& snapshot|snapshot：[IN]要查询的快照|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|查询虚拟机快照|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GetMachineMetadata|VMInfo& vmInfo|vmInfo：[OUT]虚拟机元数据信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|获取虚拟机的元数据|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GetVolumesMetadata|const VMInfo &vmInfo                                       std::unordered_map<std::string, std::string>& volsMetadata|vmInfo：[IN]所属虚拟机的信息volsMetadata：[OUT]卷的元数据信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|获取卷的元数据（目前不在使用，虚拟机元数据已包含卷信息）|


```
int32_t CNwareProtectEngine::GetVolumesMetadata(const VMInfo &vmInfo,
    std::unordered_map<std::string, std::string> &volsMetadata)
{
    return SUCCESS;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GetVolumeHandler|const VolInfo& volInfostd::shared_ptr<VolumeHandler>&volHandler|volInfo：[IN]卷信息volHandler：[OUT]卷处理句柄|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|获取卷的处理句柄|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GetSnapshotsOfVolume|const VolInfo& volInfostd::vector<VolSnapInfo>& snapList|volInfo：[IN]卷信息snapList：[OUT]返回匹配的快照列表|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|获取指定卷之前创建的所有快照|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|AllowRestoreInLocalNode|const AppProtect::RestoreJob &jobint32_t &errorCode|job：[IN]主任务参数errorCode：[OUT]错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|节点是否可执行当前恢复任务|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|AllowRestoreSubJobInLocalNode|const AppProtect::RestoreJob& jobconst AppProtect::SubJob& subJob int32_t &errorCode|job：[IN]主任务参数subJob：[IN]子任务参数errorCode：[OUT]错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|节点是否可执行当前恢复子任务|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CheckBeforeRecover|const VMInfo& vmObj|vmObj：副本虚拟机信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|恢复前检查|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GenVolPair|VMInfo &vmObjconst VolInfo &copyVolconst ApplicationResource &targetVolVolMatchPairInfo &volPairs|vmObj：[OUT]目标虚拟机对象copyVol：[IN]副本卷信息targetVol：[IN]目标卷volPairs：[OUT]卷匹配对，也做出参填充恢复目标卷信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|生成卷映射匹配对信息|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|RenameMachine|const VMInfo &vmInfoconst std::string &newName|vmInfo：[IN]虚拟机的信息newName：[IN]新名称|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|重命名虚拟机|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|PowerOnMachine|const VMInfo &vmInfo|vmInfo：[IN]虚拟机的信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|上电虚拟机|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|PowerOffMachine|const VMInfo &vmInfo|vmInfo：[IN]虚拟机的信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|下电虚拟机|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CreateMachine|VMInfo& vmInfo|vmInfo：[IN,OUT]入参包含要创建虚拟机的基本信息和卷元数据信息；出参包含创建的虚拟机的标识moref或uri|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|创建虚拟机|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|DeleteMachine|const VMInfo& vmInfo|vmInfo：[IN]要删除的虚拟机的信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|删除虚拟机|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|DetachVolume|const VolInfo& volObj|volObj：[IN]卷信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|从生产存储卸载卷，用于卷挂载到备份客户端|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|AttachVolume|const VolInfo& volObj|volObj：[IN]卷信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|挂载卷，将卷挂载到虚拟机|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CreateVolume|const VolInfo &volObjconst std::string &volMetaDataconst std::string &vmMoRef                               const DatastoreInfo &dsInfoVolInfo &newVol|volObj：待创卷的基本对象信息volMetaData：待创卷的元数据信息vmMoRef：卷所在的虚拟机morefdsInfo：数据存储信息newVol：新创卷信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|创建卷，用于恢复时创建新卷|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|DeleteVolume|const VolInfo& volObj|volObj：[IN]卷信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|删除卷，将卷从虚拟机上删除掉|


```
int32_t CNwareProtectEngine::DeleteVolume(const VolInfo &volObj)
{
    if (m_jobHandle->GetJobType() == JobType::RESTORE) {
        return SUCCESS;
    }
    return SUCCESS;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|ReplaceVolume|const VolInfo& volObj|volObj：[IN]卷信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|替换卷，将虚拟机上的卷替换成目标卷|


```
int32_t CNwareProtectEngine::ReplaceVolume(const VolInfo &volObj)
{
    return 0;
}
```

5.3.2.4 副本删除

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|AllowDelCopyInLocalNode|const AppProtect::DelCopyJob& jobActionResult& returnValue|job：[IN]主任务参数returnValue：[OUT]错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|节点是否可执行副本删除任务（有默认实现）|


```
virtual int32_t AllowDelCopyInLocalNode(const AppProtect::DelCopyJob &job, ActionResult& returnValue)
    {
        return SUCCESS;
    }
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|AllowDelCopySubJobInLocalNode|const AppProtect::DelCopyJob& jobconst AppProtect::SubJob& subJobActionResult& returnValue|job：[IN]主任务参数subJob：[IN]子任务参数returnValue：[OUT]错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|节点是否可执行副本删除子任务（有默认实现）|


```
virtual int32_t AllowDelCopySubJobInLocalNode(const AppProtect::DelCopyJob& job,
        const AppProtect::SubJob& subJob, ActionResult& returnValue)
    {
        return SUCCESS;
    }
```

5.3.2.5 即时挂载

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CheckBeforeMount|||0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|挂载前检查，检查虚拟机名称是否重复|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CheckBeforeUnmount|||0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|卸载前检查，检查虚拟机状态是否支持卸载|


```
int32_t CNwareProtectEngine::CheckBeforeUnmount()
{
    return SUCCESS;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CancelLiveMount|const VMInfo& liveVm|liveVm：[IN]即时挂载元数据|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|取消即时挂载|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CreateLiveMount|const VMInfo& copyVmVMInfo& newVm|copyVm：[IN]副本元数据newVm：[OUT]新创建即时挂载虚拟机元数据|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|创建即时挂载|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|PreHook|const ExecHookParam& para|typedef struct ExecHookParam {HookType hookType{ HookType::PRE_HOOK };JobStage stage{ JobStage::PRE_PREREQUISITE };int nextState{0};int postHookState{0};int jobExecRet{Module::SUCCESS};} ExecHookParam;|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|任务的前置钩子，用于不同引擎的差异化处理|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|PostHook|const ExecHookParam& para|typedef struct ExecHookParam {HookType hookType{ HookType::PRE_HOOK };JobStage stage{ JobStage::PRE_PREREQUISITE };int nextState{0};int postHookState{0};int jobExecRet{Module::SUCCESS};} ExecHookParam;|0 成功，非0 失败|src\AppPlugins\virtualization\src\protect_engines\ProtectEngine.h|任务的后置钩子，用于不同引擎的差异化处理|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GetDirtyRanges|const VolSnapInfo &preVolSnapshotconst VolSnapInfo &curVolSnapshotDirtyRanges &dirtyRangesconst uint64_t startOffsetuint64_t &endOffset|preVolSnapshot：[IN]上一次CBT或快照curVolSnapshot：[IN]当前快照信息dirtyRanges：[IN,OUT]该卷的增量位置信息startOffset：[IN]块的起始位置endOffset：[IN]块的结束位置|0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|获取卷特定块的增量位置信息|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|Open|const VolOpenMode& modeconst BackupSubJobInfo& jobInfo|mode：[IN]打开模式，只读或读写jobInfo：[IN]子任务对象信息|0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|打开卷，用于卷备份前的操作，如挂卷等|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|Open|const VolOpenMode& mode|mode：[IN]打开模式，只读或读写|0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|打开卷，用于卷恢复操作|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|Close|||0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|关闭卷，用于卷备份后的操作，如卸卷等|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|ReadBlocks|const uint64_t &offsetInBytesuint64_t &bufSizeInBytes                               std::shared_ptr<uint8_t[]> &bufstd::shared_ptr<uint8_t[]> &calBuffer                             std::shared_ptr<uint8_t[]> &readBuffer|offsetInBytes：[IN]起始偏移bufSizeInBytes：[IN]要读的内容长度buf：[OUT]读缓冲区calBuffer：[OUT]计算Hash缓冲区readBuffer：[OUT]读取Hash缓冲区|0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|按位置读卷中的块|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|ReadBlocks|const uint64_t &offsetInBytesuint64_t &bufSizeInBytes                               std::shared_ptr<uint8_t[]> &bufstd::shared_ptr<uint8_t[]> &calBuffer                             std::shared_ptr<uint8_t[]> &readBuffer|offsetInBytes：[IN]起始偏移bufSizeInBytes：[IN]要读的内容长度buf：[OUT]读缓冲区calBuffer：[OUT]计算Hash缓冲区readBuffer：[OUT]读取Hash缓冲区|0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|按位置读卷中的块|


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

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GetVolumeSize|||卷大小|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|获取卷大小|


```
uint64_t CloudVolumeHandler::GetVolumeSize()
{
    return m_volSizeInBytes;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|TestDeviceConnection|const std::string& authExtendInfoint32_t& erroCode|authExtendInfo：[IN]存储认证信息erroCode：[OUT]错误码|0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|检查卷对应生产存储连通性|


```
int32_t CloudVolumeHandler::TestDeviceConnection(const std::string &authExtendInfo, int32_t &erroCode)
{
    return SUCCESS;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|CleanLeftovers|||0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|清理资源|


```
int32_t CloudVolumeHandler::CleanLeftovers()
{
    return SUCCESS;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|Flush|||0 成功，非0 失败|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|刷新缓冲区|


```
int32_t CloudVolumeHandler::Flush()
{
    return m_spDeviceFile->Flush() == DISK_DEVICE_OK ? Module::SUCCESS : Module::FAILED;
}
```

|接口名称|参数|参数说明|返回值|接口所在文件|接口作用说明|
|--|--|--|--|--|--|
|GetDiskDeviceFile|||磁盘文件对象|src\AppPlugins\virtualization\src\volume_handlers\VolumeHandler.h|获取磁盘文件对象|


```
std::shared_ptr<DiskDeviceFile> GetDiskDeviceFile() override
    {
        return m_spDeviceFile;
    }
```

### 5.3.3. 开发工具介绍<a name="ZH-CN_TOPIC_0000002403642325"></a>

VSCode

CLion

### 5.3.4. 编译步骤介绍<a name="ZH-CN_TOPIC_0000002370042746"></a>

1. 在protect\_engines目录增加新的引擎

2. 在目录下编写.cpp和.h文件

3. 在目录下编写对应的CMakeLists

![](figures/zh-cn_image_0000002407612276.png)

4. 将新加的引擎加入protect\_engines的CMakelists

![](figures/zh-cn_image_0000002407611980.png)

5. 将新引擎加入virtualization目录下的CMakeLists

![](figures/zh-cn_image_0000002407612236.png)

# 6. Demo开发指导<a name="ZH-CN_TOPIC_0000002403639965"></a>


## 6.1. 文件集Demo<a name="ZH-CN_TOPIC_0000002403720105"></a>

>![](public_sys-resources/icon-note.gif) **说明：** 
>此demo聚焦文件集备份流程，引导开发者快速熟悉业务代码，恢复流程请参考实际业务代码自行实现。




### 6.1.1. 界面插件Demo<a name="ZH-CN_TOPIC_0000002370040398"></a>

一、资源接入

1.  先后执行命令，创建组件和模块

    ng g m demo-fileset --routing

    ng g c demo-fileset --module=demo-fileset

2.  修改全局文件data-map.config.ts 在Resource\_Type、Application\_Type中增加类型

    ![](figures/zh-cn_image_0000002408618500.png)

    ![](figures/zh-cn_image_0000002408665946.png)

    protection.const.ts的ResourceType和ApplicationType中增加类型

    ![](figures/zh-cn_image_0000002408467284.png)

    ![](figures/zh-cn_image_0000002408467876.png)

    resource-catalogs.const.ts的RESOURCE\_CATALOGS 增加类型

    ![](figures/zh-cn_image_0000002408624028.png)

    permission.consts.ts 中新增保护路由和副本数据路由，然后将路由加到下方的URL\_PERMISSION中

    ![](figures/zh-cn_image_0000002442191305.png)

    ![](figures/zh-cn_image_0000002442192133.png)

    app-utils.service.ts在fileService中新增类型

    ![](figures/zh-cn_image_0000002408469024.png)

3.  修改app.component.ts和file-service-routing.module.ts

    ![](figures/zh-cn_image_0000002429476717.png)

    ![](figures/zh-cn_image_0000002408474564.png)

4.  demo-fileset组件中引入aui-database-template，配置configParams参数。

    html中使用aui-database-template组件

    ![](figures/zh-cn_image_0000002408635328.png)

    ts中定义config参数，传入activeIndex、tableCols、tableOpts

    ![](figures/zh-cn_image_0000002408741314.png)

    做完以上步骤，会看到如下界面

    ![](figures/zh-cn_image_0000002429491565.png)

5.  创建注册组件 ng g c demo-fileset-register --module

    并将该组件引入到demo-fileset.component.ts，添加到config参数中的registerComponent。

    ![](figures/zh-cn_image_0000002429511501.png)

    注册组件需要实现两个功能，一个是创建表单收集用户填写的信息，一个是实现onOK函数调用service实现

    表单组件使用lv-form，传入formGroup，

    ![](figures/zh-cn_image_0000002442218989.png)

    在ts中使用FormBuilder创建表单，BaseUtilService.VALID封装了一些常用的校验函数。

    ![](figures/zh-cn_image_0000002408659754.png)

6.  接下来就是获取客户端，调用ClientManagerApiService.queryAgentListInfoUsingGET获取客户端，只需要传pluginType: \`\{资源类型\}Plugin\`。默认使用pageNo:0，pageSize:200参数查询。可以调用AppUtilsService中的getResourceByRecursion实现递归查询数据，

    ![](figures/zh-cn_image_0000002442224029.png)

7.  最后一步就是实现onOK函数

    注册资源只需要调用ProtectService.CreateResource接口，最简单版本的参数如下

    ![](figures/zh-cn_image_0000002442224437.png)

    通过以上步骤，简单的注册界面就弄好了，参数填写完毕后，点击注册按钮就可以下发接口

    ![](figures/zh-cn_image_0000002408664946.png)

    ![](figures/zh-cn_image_0000002408665422.png)

    以上是资源接入的流程，实际开发中还会有查询客户端、安全校验等复杂流程。

二、保护

1.  app-utils.service中定义好类型后，SLA创建界面会自动适配该应用，创建时使用的类型为appUtilsService中记录的slaId。

    ![](figures/zh-cn_image_0000002398415918.png)

    ![](figures/zh-cn_image_0000002442104781.png)

2.  sla.component.ts组件中增加FilesetDemo适配，这样注册完后sla列表就能正常展示

    ![](figures/zh-cn_image_0000002408506154.png)

    ![](figures/zh-cn_image_0000002442105369.png)

3.  select-sla组件中适配FileSetDemo类型，Common指的是金银铜，DemoFileset指的是上一步创建的SLA

    ![](figures/zh-cn_image_0000002408665690.png)

4.  这里需要检查database-template.component中getProtectType函数。该函数按照activeIndex返回类型，默认会返回ProtectResourceCategory.GeneralDB。

    ![](figures/zh-cn_image_0000002442422253.png)

    ProtectService会按照getProtectType返回的类型去protect-config中寻找对应的组件。默认使用ProtectResourceCategory.GeneralDB的配置，只支持选择SLA。

    ![](figures/zh-cn_image_0000002442300813.png)

    ProtectResourceCategory.GeneralDB不满足需求可以在protect-config.ts中适配FilesetDemo类型。

    ![](figures/zh-cn_image_0000002408741518.png)

5.  还有protect.service.ts需要修改，createProtect和modifyProtect需要按照应用分类执行对应的函数。

    ![](figures/zh-cn_image_0000002408672250.png)

6.  以上步骤做完后，会看到如下界面。

    ![](figures/zh-cn_image_0000002408506402.png)

7.  点击保护完成后，修改take-manual-bakcup.component组件，让Demo支持全量、增量、差异、日志备份

    ![](figures/zh-cn_image_0000002408666434.png)

8.  修改成功后手动备份展示如下，支持的策略就是上面写的全量、增量、差异和日志。

    ![](figures/zh-cn_image_0000002407896672.png)

三、恢复

1.  适配资源详情中的副本列表，修改resource-detail.service.ts，加入Demo类型

    ![](figures/zh-cn_image_0000002408666698.png)

    作用是点击资源名称时，会弹出资源详情抽屉，可以查看总览、副本数据以及任务

    ![](figures/zh-cn_image_0000002441619557.png)

2.  在app/business/explore/copy-data中新增copy-demo-fileset组件，

    ng g m copy-demo-fileset --routing

    ng g c copy-demo-file --module=copy-demo-fileset

    routing.module中默认匹配Demo组件

    ![](figures/zh-cn_image_0000002408744166.png)

3.  然后引入copy-file-service-routing.module.ts中

    ![](figures/zh-cn_image_0000002442106053.png)

    html中使用公用组件

    ![](figures/zh-cn_image_0000002441634637.png)

    ts中定义header和resourceType

    ![](figures/zh-cn_image_0000002442106061.png)

4.  备份完成后就能在数据利用里看到副本

    ![](figures/zh-cn_image_0000002441640205.png)

5.  在protection/host-app/demo-fileset中创建组件demo-fileset-restore，将其加入到restore.service.ts中

    ![](figures/zh-cn_image_0000002408085108.png)

    点击恢复功能可以看到DemoFilesetRestore已生效。

    ![](figures/zh-cn_image_0000002441645825.png)

6.  恢复组件中同样需要使用lv-form表单和实现restore函数，restore函数调用RestoreService.CreateRestoreTask就能下发恢复任务

    ![](figures/zh-cn_image_0000002408510602.png)

### 6.1.2. 控制面插件Demo<a name="ZH-CN_TOPIC_0000002370200274"></a>

1. 公共部分的修改

新增文件集插件应用时，首先需要新增SubTypeEnum，这里以新增FILESET\_DEMO为例。

1.1 在src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/common/enums/resource\_enum.py文件中，classResourceSubTypeWithOrderEnum\(Enum\)类中新增以下代码:

```
FILESET_DEMO = ("FilesetDemo", 999)
```

class ResourceSubTypeEnum\(str, Enum\)类中新增以下代码：

```
FILESET_DEMO = "FilesetDemo"
```

1.2 在src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-common/src/main/java/openbackup/system/base/sdk/resource/model/ResourceSubTypeEnum.java文件中，publicenumResourceSubTypeEnum类中新增以下代码：

```
 /**
  * 文件集插件demo
  */
 FILESET_DEMO(999,"FilesetDemo","FilesetDemo")
```

1.3 新增高级保护参数，在/REST\_API/src/ProtectManager/component/PM\_Data\_Protection\_Service/src/app/protection/object/schemas/extends/params/fileset\_protection\_ext\_param.py文件中修改support\_value

![](figures/zh-cn_image_0000002408932286.png)

在src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-framework/pm-access-framework/pm-protection-access-framework/src/main/resources/config/application/agent-application.yaml新增以下类

![](figures/zh-cn_image_0000002408772422.png)

2. FILESET\_DEMO PM插件的实现

文件集PM插件demo的代码存放位置为src/ProtectManager/component/PM\_System\_Base\_Common\_Service/src/pm-plugins/pm-file-protection-plugins/pm-demo-protection-plugin

文件集PM插件demo的具体实现文件的位置为pm-demo-protection-plugin/src/main/java/openbackup/demo/protection/access/provider/

如图：

![](figures/zh-cn_image_0000002442311181.png)

对于备份流程，需要创建以下几个文件，并对主要的函数进行实现

```
DemoBackupInterceptorProvider.java
DemoProvider.java
DemoAgentProvider.java
DemoCommonJobProvider.java
```

DemoBackupInterceptorProvider.java

自定义资源提供者（ResourceProvider） 的实现类，用于在备份保护系统中管理“文件集Demo”类型的资源：

```
public BackupTask initialize(BackupTask backupTask) // 构造函数
public boolean applicable(String subType) // 判断当前资源是否由本 Provider 处理
```

DemoProvider.java

资源检查

```
 public DemoProvider(ResourceService resourceService) // 构造函数
 public boolean applicable(ProtectedResource object) // 判断当前资源是否由本 Provider 处理
 public void beforeCreate(ProtectedResource resource) // 在创建资源前检查是否存在该资源
 public void beforeUpdate(ProtectedResource resource) // 在更新资源前检查是否存在该资源
 public boolean supplyDependency(ProtectedResource resource) // 返回是否能提供依赖项
```

DemoAgentProvider.java

一个主机代理资源提供者（ResourceProvider） 的实现类

```
public boolean applicable(ProtectedResource resource) //判断当前资源是否由本 Provider 处理
public boolean supplyDependency(ProtectedResource resource) //环境资源是否支持当前任务类型
public void cleanUnmodifiableFieldsWhenUpdate(ProtectedResource resource) //配置资源参数
```

DemoCommonJobProvider.java

在创建备份任务时，自动从资源里提取操作系统类型（OS Type），并注入到任务的扩展信息中，为后续流程做准备。

```
 public boolean applicable(String subtype) //判断当前资源是否由本 Provider 处理
 public void intercept(Job insertJob) //根据不同任务类型，在扩展信息中添加扩展操作系统
```

DemoEnvironmentProvider.java

主要用于主机环境资源与资源接入\(demo中不涉及\)

```
public List<ProtectedResource> scan(ProtectedEnvironment environment) //扫描当前主机所有资源
public void register(ProtectedEnvironment environment) // demo中不需要实现
public PageListResponse<ProtectedResource> browse(ProtectedEnvironment environment,BrowseEnvironmentResourceConditions environmentConditions) //资源列表（demo中不需要实现）
```

3. 编译构建

对于新增PM插件FILESET\_DEMO，需要修改以下工程构建文件（需要根据实际情况修改）

3.1 在pm-demo-protection文件夹中新增pom.xml文件，可参考pm-obs-protection对新增的工程文件进行设置:

注意需要设置对应的 artifactId

```
<artifactId>pm-demo-protection-plugin</artifactId>
```

3.2 在pm-demo-protection同级的pom.xml文件中新增以下构建依赖:

```
<modules>
    <module>pm-obs-protection-plugin</module>
    <module>pm-demo-protection-plugin</module>（新增）
</modules>
```

### 6.1.3. 文件插件Demo<a name="ZH-CN_TOPIC_0000002403720109"></a>

1. 在新增文件集插件应用时，首先需要新增备份和恢复需要使用的公共模块，这里以新增应用demo为例。

公共模块代码的存放位置为:

src/AppPlugins/file/src/common/demo

将新增demo的公共结构体放在DemoCommonStruct.h，将公共函数和流程的声明放在DemoCommonService.h，需要实现的函数放在DemoCommonService.cpp

![](figures/zh-cn_image_0000002430441201.png)

参考5.1.2章节中的介绍，新增一款Demo应用时需要实现以下接口

![](figures/zh-cn_image_0000002396853258.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>新增的类需要放在命名空间FilePlugin中，DemoComminService需要继承框架中的BasicJob。
>任务流程函数在这里声明为纯虚函数，在之后的backup和restore子类中进行实现。

2. 实现Demo的备份流程

![](figures/zh-cn_image_0000002396864400.png)

在src/AppPlugins/file/src/file\_service目录下创建demo\_backup

在DemoBackup类需要继承DemoCommonService类，同时对备份流程接口函数进行重写

![](figures/zh-cn_image_0000002430351349.png)

Demo中均实现了每个函数中日志的打印

![](figures/zh-cn_image_0000002397112768.png) ![](figures/zh-cn_image_0000002396953736.png)

>![](public_sys-resources/icon-note.gif) **说明：** 
>每个函数退出之前需要对agent上报任务状态，否则agent收不到任务状态会导致agent和UBC认为任务未完成，不会下发下一个阶段的任务。
>同时在生成子任务的流程中需要生成一个子任务，否则子任务列表为空。在这种情况下，生成子任务函数后会agent会直接调用后置任务，不会调用执行子任务。

