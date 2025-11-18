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
import {
  assign,
  cloneDeep,
  each,
  every,
  filter,
  find,
  forEach,
  get,
  includes,
  intersection,
  isArray,
  isEmpty,
  isFunction,
  isNil,
  isObject,
  isString,
  isUndefined,
  keys as _keys,
  map,
  set,
  size,
  some,
  split,
  startsWith,
  trim,
  uniqBy
} from 'lodash';
import {
  CommonConsts,
  MultiCluster,
  Page_Size_Options,
  Table_Size,
  ThemeEnum
} from '../consts/common.const';
import { DataMap } from '../consts/data-map.config';
import {
  OPERATE_PERMISSION,
  RoleOperationAuth,
  RoleType,
  RouterUrl,
  URL_PERMISSION,
  URL_PERMISSION_CLOUD_BACKUP,
  URL_PERMISSION_CYBER_ENGINE,
  URL_PERMISSION_HYPER_DETECT
} from '../consts/permission.const';
import { ApplicationType, RestoreFileType } from '../consts/protection.const';

export const E6000SupportApplication = [
  //数据库
  ApplicationType.Oracle,
  ApplicationType.SQLServer,
  ApplicationType.MySQL,
  ApplicationType.Dameng,
  ApplicationType.GoldenDB,
  ApplicationType.PostgreSQL,
  ApplicationType.OceanBase,
  ApplicationType.MongoDB,
  ApplicationType.Informix,
  ApplicationType.OpenGauss,
  ApplicationType.AntDB,
  // 虚拟化
  ApplicationType.Vmware,
  ApplicationType.FusionCompute,
  ApplicationType.FusionOne,
  // 文件系统
  ApplicationType.Fileset,
  ApplicationType.NASShare,
  //云
  ApplicationType.OpenStack,
  ApplicationType.HCSCloudHost
];

export const E6000SupportAppValue = [
  // 主机
  DataMap.Resource_Type.UBackupAgent.value,
  //数据库
  DataMap.Resource_Type.oracleCluster.value,
  DataMap.Resource_Type.SQLServerDatabase.value,
  DataMap.Resource_Type.MySQLCluster.value,
  DataMap.Resource_Type.Dameng_singleNode.value,
  DataMap.Resource_Type.goldendbCluter.value,
  DataMap.Resource_Type.PostgreSQLInstance.value,
  DataMap.Resource_Type.OceanBaseCluster.value,
  DataMap.Resource_Type.MongodbSingleInstance.value,
  DataMap.Resource_Type.OpenGauss_instance.value,
  DataMap.Resource_Type.AntDBInstance.value,
  DataMap.Resource_Type.informixService.value,
  // 虚拟化
  DataMap.Resource_Type.FusionCompute.value,
  DataMap.Resource_Type.fusionOne.value,
  // 文件系统
  DataMap.Resource_Type.fileset.value,
  DataMap.Resource_Type.NASShare.value,
  //云
  DataMap.Resource_Type.openStackProject.value,
  DataMap.Resource_Type.HCSCloudHost.value
];

export const hcsNoSupportApplication = [
  ApplicationType.LightCloudGaussDB,
  ApplicationType.KubernetesStatefulSet,
  ApplicationType.OpenStack,
  ApplicationType.LocalLun,
  ApplicationType.LocalFileSystem
];

export const hcsFilterUrl = [
  '/login',
  RouterUrl.Home,
  RouterUrl.Init,
  RouterUrl.ErrorPage
];

export const distributedFilterUrl = [
  RouterUrl.ProtectionDoradoFileSystem,
  RouterUrl.ExploreCopyDataFileSystem,
  RouterUrl.ExploreLiveMountFileSystem,
  RouterUrl.ExploreRansomwareDoradoFileSystem,
  RouterUrl.SftpService,
  RouterUrl.ExplorePolicyAirgap,
  RouterUrl.ExploreLiveMountFileset,
  RouterUrl.ExploreLiveMountNasShared,
  RouterUrl.SystemSamlSsoConfig,
  RouterUrl.ProtectionCommonShare,
  RouterUrl.ProtectionActiveDirectory,
  RouterUrl.ExploreCopyDataActiveDirectory,
  RouterUrl.ProtectionHostAppExchange,
  RouterUrl.ExploreCopyDataDatabaseExchange
];

export const decoupleFilterUrl = [
  RouterUrl.SftpService,
  RouterUrl.ProtectionDoradoFileSystem,
  RouterUrl.ExploreCopyDataFileSystem,
  RouterUrl.ExploreLiveMountFileSystem,
  RouterUrl.ExploreRansomwareDoradoFileSystem,
  RouterUrl.ProtectionCommonShare
];

/**
 * 通过url权限表，获取当前角色查看的menu
 */
export function getAccessibleMenu(menu, cookie, i18n, absolute = true): any {
  // 若角色为RBAC自定义角色，则视为数据保护管理员，拥有与数据保护管理员相同的页面访问权限
  const role = cookie.role || RoleType.DataProtectionAdmin;
  let auth = URL_PERMISSION[role] || '';
  if (
    i18n.get('deploy_type') === DataMap.Deploy_Type.cloudbackup.value ||
    i18n.get('deploy_type') === DataMap.Deploy_Type.cloudbackup2.value
  ) {
    auth = URL_PERMISSION_CLOUD_BACKUP[cookie.role] || '';
  } else if (
    i18n.get('deploy_type') === DataMap.Deploy_Type.hyperdetect.value
  ) {
    auth = URL_PERMISSION_HYPER_DETECT[cookie.role] || '';
  } else if (
    i18n.get('deploy_type') === DataMap.Deploy_Type.cyberengine.value
  ) {
    auth = URL_PERMISSION_CYBER_ENGINE[cookie.role] || '';
  }

  if (
    cookie.get('userType') === DataMap.loginUserType.saml.value &&
    cookie.role === 2
  ) {
    auth = filter(auth, item => {
      return !includes([RouterUrl.InsightPerformance], item);
    });
  }

  if (cookie.get('userType') === CommonConsts.HCS_USER_TYPE) {
    auth = filter(auth, item => {
      return !includes(hcsFilterUrl, item);
    });
  }

  if (i18n.get('deploy_type') === DataMap.Deploy_Type.e6000.value) {
    auth = filter(auth, item => {
      return !includes(distributedFilterUrl, item);
    });
  }

  if (
    includes(
      [
        DataMap.Deploy_Type.decouple.value,
        DataMap.Deploy_Type.openDecouple.value
      ],
      i18n.get('deploy_type')
    )
  ) {
    auth = filter(auth, item => {
      return !includes(decoupleFilterUrl, item);
    });
  }

  const filterMenu = item => {
    return filter(item, o => {
      if (o.items) {
        o.items = filterMenu(o.items);
        return o.items.length;
      }
      if (
        o.childrenLink &&
        !!size(intersection(o.childrenLink, auth)) &&
        o.routerLink
      ) {
        o.childrenLink = intersection(o.childrenLink, auth);
        o.routerLink = o.childrenLink[0];
      }
      if (o.routerLink.includes('/report-detail')) {
        return auth.includes('/report-detail');
      }
      if (o.routerLink.includes('/explore/modify-drill')) {
        return auth.includes('/explore/modify-drill');
      }
      if (o.routerLink.includes('/explore/drill-detail')) {
        return auth.includes('/explore/drill-detail');
      }
      if (o.routerLink.includes('/explore/drill-execute-log')) {
        return auth.includes('/explore/drill-execute-log');
      }
      return (
        (auth.indexOf(`${absolute ? '' : '/'}${o.routerLink}`) !== -1 ||
          !!size(intersection(o.childrenLink, auth))) &&
        !o.hidden
      );
    });
  };
  const rootLink = item => {
    if (item.items) {
      return rootLink(item.items[0]);
    }
    return item.routerLink;
  };
  const resetLink = items => {
    each(items, item => {
      if (item.routerLink) {
        item.routerLink = rootLink(item);
      }
    });
  };
  resetLink(filterMenu(menu));
  return filterMenu(menu);
}

export function getAccessibleUrl(url, cookie, i18n, absolute = false) {
  const menus = [{ routerLink: url }];
  return getAccessibleMenu(menus, cookie, i18n, absolute);
}

/**
 * 通过操作项权限表，获取当前角色查看的操作项
 * @param role 角色
 */
export function getAccessibleViewList(role) {
  let auth = OPERATE_PERMISSION[role] || [],
    map: any = {};
  if (
    getUserTypeByCookie() === CommonConsts.HCS_USER_TYPE ||
    getUserTypeByCookie() === CommonConsts.DME_USER_TYPE
  ) {
    auth = OPERATE_PERMISSION[RoleType.DataProtectionAdmin];
  }
  // rbac自定义角色
  if (((role && isNaN(Number(role))) || isNaN(role)) && isEmpty(auth)) {
    auth = OPERATE_PERMISSION[RoleType.DataProtectionAdmin];
  }
  auth.forEach(item => (map[item] = true));
  return map;
}

/**
 * 通过当前角色，过滤支持的操作项
 * @param role 角色
 */
export function getPermissionMenuItem(menus, role = null) {
  const authMap = getAccessibleViewList(isNil(role) ? _getRoleCookies() : role);
  const roleOperationAuth = RoleOperationAuth;
  const filterMenu = (source: any) => {
    forEach(source, item => {
      if (item?.hidden) {
        return;
      } // 已隐藏不处理

      // 叶子节点
      if (!item.items || !item.items.length) {
        item.hidden = !(
          isNil(item.permission) ||
          authMap[item.permission] ||
          includes(roleOperationAuth, item.permission)
        );
        return;
      }

      filterMenu(item.items);
      item.hidden = item.items.every(o => o.hidden);

      // 如果只有一个显示子项
      const showItems = filter(item.items, o => !o.hidden);
      if (showItems.length === 1) {
        assign(item, showItems[0]);
        delete item.items;
      }
    });
  };

  filterMenu(menus);

  const displayMenus = menus.filter(item => !item.hidden);

  // 如果最后非隐藏项 配置divide需要移除
  delete (displayMenus[displayMenus.length - 1] || ({} as any)).divide;
  return displayMenus;
}

/**
 * 获取角色对应枚举索引
 * @returns {String|void} 角色对应枚举索引
 */
function _getRoleCookies(): string | void {
  const cookies = document.cookie.split(';');

  // tslint:disable-next-line: prefer-for-of
  for (let i = 0; i < cookies.length; i++) {
    const cookiePair = cookies[i].split('=');
    if (cookiePair[0].trim() === 'role') {
      return decodeURIComponent(cookiePair[1]);
    }
  }

  return null;
}

/**
 * 获取当前userType
 * @param object 对象
 */
function getUserTypeByCookie() {
  const cookies = document.cookie.split(';');
  for (let i = 0; i < cookies.length; i++) {
    const cookiePair = cookies[i].split('=');
    if (cookiePair[0].trim() === 'userType') {
      return decodeURIComponent(cookiePair[1]);
    }
  }
  return '';
}

/**
 * 随机生成不相同的Modal Key
 *
 * @return  {[type]}  [return description]
 */
export function guid() {
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
    const r = (Math.random() * 16) | 0,
      v = c == 'x' ? r : (r & 0x3) | 0x8;
    return v.toString(16);
  });
}

/**
 * 比较2个对象属性值是否一致
 * @param object 对象
 */
export function deepEqualObject(object, newObject): boolean {
  const keys = _keys(object);
  const keysNew = _keys(newObject);
  if (size(keys) !== size(keysNew)) {
    return false;
  }

  for (let index = 0; index < size(keys); index++) {
    const val = object[keys[index]];
    const valNew = newObject[keys[index]];
    if (isUndefined(valNew)) {
      return false;
    }
    const bothObject = isObject(val) && isObject(valNew);
    if (
      (bothObject && !deepEqualObject(val, valNew)) ||
      (!bothObject &&
        trim(val) !== trim(valNew) &&
        Math.floor(new Date(val).getTime() / 1000) !==
          Math.floor(new Date(valNew).getTime() / 1000))
    ) {
      return false;
    }
  }
  return true;
}

export function getTableOptsItems(optItems, item, self) {
  const optsItems =
    optItems === self?.optItems ? cloneDeep(optItems) : optItems;
  each(optsItems, opt => {
    if (isFunction(opt.displayCheck)) {
      opt.hidden = !opt.displayCheck.call(self, [item]);
    } else {
      opt.hidden = false;
    }
    opt.disabledTips = '';
    if (isFunction(opt.onClick)) {
      const callback = opt.onClick;
      opt.onClick = event => {
        callback.call(self, [item], event);
      };
    }
    if (isFunction(opt.disableCheck)) {
      assign(opt, {
        disabled: opt.disableCheck.call(self, [item])
      });
    }
  });
  return optsItems;
}

// 复制到剪贴板
export function copyClipboard(value) {
  const el = document.createElement('textarea');
  el.value = value;
  el.setAttribute('readonly', '');
  el.style.position = 'absolute';
  el.style.left = '-10000px';
  document.body.appendChild(el);
  el.select();
  document.execCommand('copy');
  document.body.removeChild(el);
}

export function extendSlaInfo(resource) {
  assign(resource, {
    protection_status: resource?.protectionStatus
  });
  if (!resource || !resource.protectedObject) {
    return;
  }
  assign(resource, {
    protection_status:
      resource['protectedObject']['protectionStatus'] ||
      resource['protectionStatus'],
    sla_id: resource['protectedObject']['slaId'],
    sla_name: resource['protectedObject']['slaName'],
    sla_compliance: resource['protectedObject']['slaCompliance'],
    sla_status: resource['protectedObject']['status'] === 1
  });
}

export function extendDesesitizationInfo(resource) {
  if (!resource.resourceDesesitization) {
    assign(resource, {
      desesitization_status:
        DataMap.Desensitization_Status.not_desesitize.value,
      identification_status: DataMap.Identification_Status.not_identified.value
    });
    return;
  }
  assign(resource, {
    desesitization_status: resource.resourceDesesitization.desesitizationStatus,
    identification_status: resource.resourceDesesitization.identificationStatus,
    desesitization_policy_id:
      resource.resourceDesesitization.desesitizationPolicyId,
    desesitization_policy_name:
      resource.resourceDesesitization.desesitizationPolicyName
  });
}

export function filterBackupType(item, resourceType, i18n) {
  if (!!size(intersection([DataMap.Resource_Type.MySQL.value], resourceType))) {
    return item.value !== DataMap.CopyData_Backup_Type.permanent.value;
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.virtualMachine.value,
          DataMap.Resource_Type.cNwareVm.value,
          DataMap.Resource_Type.HCIVm.value,
          DataMap.Resource_Type.APSCloudServer.value,
          DataMap.Resource_Type.APSResourceSet.value,
          DataMap.Resource_Type.APSZone.value,
          DataMap.Resource_Type.nutanixVm.value,
          DataMap.Resource_Type.hyperVVm.value
        ],
        resourceType
      )
    )
  ) {
    if (item.value === DataMap.CopyData_Backup_Type.incremental.value) {
      item.label = i18n.get('protection_incremental_forever_full_label');
    }
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.incremental.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.HDFSFileset.value,
          DataMap.Resource_Type.HiveBackupSet.value
        ],
        resourceType
      )
    )
  ) {
    if (item.value === DataMap.CopyData_Backup_Type.incremental.value) {
      item.label = i18n.get('protection_incremental_forever_full_label');
    }
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.incremental.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection([DataMap.Resource_Type.HBaseBackupSet.value], resourceType)
    )
  ) {
    if (item.value === DataMap.CopyData_Backup_Type.incremental.value) {
      item.label = i18n.get('protection_incremental_forever_full_label');
    }
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.incremental.value,
        DataMap.CopyData_Backup_Type.log.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.NASFileSystem.value,
          DataMap.Resource_Type.ndmp.value
        ],
        resourceType
      )
    )
  ) {
    return includes([DataMap.CopyData_Backup_Type.permanent.value], item.value);
  } else if (
    !!size(intersection([DataMap.Resource_Type.NASShare.value], resourceType))
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.permanent.value,
        DataMap.CopyData_Backup_Type.incremental.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.Redis.value,
          DataMap.Resource_Type.ActiveDirectory.value
        ],
        resourceType
      )
    )
  ) {
    return includes([DataMap.CopyData_Backup_Type.full.value], item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.HCSCloudHost.value,
          DataMap.Resource_Type.openStackCloudServer.value
        ],
        resourceType
      )
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.permanent.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.fusionComputeVirtualMachine.value,
          DataMap.Resource_Type.FusionCompute.value,
          DataMap.Resource_Type.fusionOne.value
        ],
        resourceType
      )
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.permanent.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.PostgreSQLInstance.value,
          DataMap.Resource_Type.PostgreSQLClusterInstance.value
        ],
        resourceType
      )
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.log.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.Dameng.value,
          DataMap.Resource_Type.Dameng_singleNode.value,
          DataMap.Resource_Type.GaussDB_T.value,
          DataMap.Resource_Type.gaussdbTSingle.value,
          DataMap.Resource_Type.oracle.value,
          DataMap.Resource_Type.oraclePDB.value
        ],
        resourceType
      )
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.log.value,
        DataMap.CopyData_Backup_Type.diff.value,
        DataMap.CopyData_Backup_Type.incremental.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.OpenGauss.value,
          DataMap.Resource_Type.OpenGauss_instance.value
        ],
        resourceType
      )
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.incremental.value,
        DataMap.CopyData_Backup_Type.log.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection([DataMap.Resource_Type.Dameng_cluster.value], resourceType)
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.diff.value,
        DataMap.CopyData_Backup_Type.incremental.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [DataMap.Resource_Type.OpenGauss_database.value],
        resourceType
      )
    )
  ) {
    return includes([DataMap.CopyData_Backup_Type.full.value], item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.KingBaseInstance.value,
          DataMap.Resource_Type.KingBaseClusterInstance.value
        ],
        resourceType
      )
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.incremental.value,
        DataMap.CopyData_Backup_Type.log.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [DataMap.Resource_Type.lightCloudGaussdbInstance.value],
        resourceType
      )
    )
  ) {
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.diff.value,
        DataMap.CopyData_Backup_Type.log.value
      ],
      item.value
    );
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.kubernetesNamespaceCommon.value,
          DataMap.Resource_Type.kubernetesDatasetCommon.value
        ],
        resourceType
      )
    )
  ) {
    if (item.value === DataMap.CopyData_Backup_Type.incremental.value) {
      item.label = i18n.get('protection_incremental_forever_full_label');
    }
    return includes(
      [
        DataMap.CopyData_Backup_Type.full.value,
        DataMap.CopyData_Backup_Type.incremental.value
      ],
      item.value
    );
  }

  if (
    !!size(
      intersection(
        [DataMap.Resource_Type.ElasticsearchBackupSet.value],
        resourceType
      )
    ) &&
    item.value === DataMap.CopyData_Backup_Type.incremental.value
  ) {
    item.label = i18n.get('protection_incremental_forever_full_label');
  }

  return item;
}

export function filterGeneratedBy(item, resourceType) {
  if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.oracle.value,
          DataMap.Resource_Type.oraclePDB.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.liveMount.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.Imported.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection([DataMap.Resource_Type.virtualMachine.value], resourceType)
    )
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.liveMount.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value,
      DataMap.CopyData_generatedType.Imported.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.cNwareVm.value,
          DataMap.Resource_Type.HCIVm.value,
          DataMap.Resource_Type.nutanixVm.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.liveMount.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(intersection([DataMap.Resource_Type.ImportCopy.value], resourceType))
  ) {
    return [
      DataMap.CopyData_generatedType.import.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.download.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.HDFSFileset.value,
          DataMap.Resource_Type.HBaseBackupSet.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.Imported.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.HiveBackupSet.value,
          DataMap.Resource_Type.ElasticsearchBackupSet.value,
          DataMap.Resource_Type.AntDBInstance.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.NASFileSystem.value,
          DataMap.Resource_Type.NASShare.value,
          DataMap.Resource_Type.ndmp.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.liveMount.value,
      DataMap.CopyData_generatedType.Imported.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(intersection([DataMap.Resource_Type.MySQL.value], resourceType))
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.liveMount.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.GaussDB_T.value,
          DataMap.Resource_Type.gaussdbTSingle.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.HCSCloudHost.value,
          DataMap.Resource_Type.openStackCloudServer.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  } else if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.Redis.value,
          DataMap.Resource_Type.Dameng.value,
          DataMap.Resource_Type.Dameng_cluster.value,
          DataMap.Resource_Type.Dameng_singleNode.value,
          DataMap.Resource_Type.OpenGauss.value,
          DataMap.Resource_Type.OpenGauss_database.value,
          DataMap.Resource_Type.OpenGauss_instance.value,
          DataMap.Resource_Type.FusionCompute.value,
          DataMap.Resource_Type.fusionComputeVirtualMachine.value,
          DataMap.Resource_Type.fusionOne.value,
          DataMap.Resource_Type.PostgreSQLInstance.value,
          DataMap.Resource_Type.PostgreSQLClusterInstance.value,
          DataMap.Resource_Type.KingBaseInstance.value,
          DataMap.Resource_Type.KingBaseClusterInstance.value,
          DataMap.Resource_Type.kubernetesNamespaceCommon.value,
          DataMap.Resource_Type.kubernetesDatasetCommon.value,
          DataMap.Resource_Type.hyperVVm.value
        ],
        resourceType
      )
    )
  ) {
    return [
      DataMap.CopyData_generatedType.replicate.value,
      DataMap.CopyData_generatedType.backup.value,
      DataMap.CopyData_generatedType.tapeArchival.value,
      DataMap.CopyData_generatedType.cloudArchival.value,
      DataMap.CopyData_generatedType.cascadedReplication.value,
      DataMap.CopyData_generatedType.reverseReplication.value
    ].includes(item.value);
  }
  return item;
}

export function filterJobType(item, resourceType) {
  if (
    includes(
      [
        DataMap.Resource_Type.oracle.value,
        DataMap.Resource_Type.oraclePDB.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.live_restore_job.value,
        DataMap.Job_type.live_mount_job.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes([DataMap.Resource_Type.virtualMachine.value], resourceType)
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.live_restore_job.value,
        DataMap.Job_type.live_mount_job.value,
        DataMap.Job_type.unmout.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.migrate.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (includes([DataMap.Resource_Type.cNwareVm.value, DataMap.Resource_Type.HCIVm.value], resourceType)) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.live_restore_job.value,
        DataMap.Job_type.live_mount_job.value,
        DataMap.Job_type.unmout.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.migrate.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copyExpired.value,
        DataMap.Job_type.copies_verify_job.value
      ],
      item.value
    );
  } else if (resourceType === DataMap.Resource_Type.ImportCopy.value) {
    return includes(
      [
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.HDFSFileset.value,
        DataMap.Resource_Type.HBaseBackupSet.value,
        DataMap.Resource_Type.HiveBackupSet.value,
        DataMap.Resource_Type.ElasticsearchBackupSet.value,
        DataMap.Resource_Type.OpenGauss.value,
        DataMap.Resource_Type.OpenGauss_database.value,
        DataMap.Resource_Type.OpenGauss_instance.value,
        DataMap.Resource_Type.Dameng_singleNode.value,
        DataMap.Resource_Type.Dameng_cluster.value,
        DataMap.Resource_Type.Dameng.value,
        DataMap.Resource_Type.GaussDB_T.value,
        DataMap.Resource_Type.gaussdbTSingle.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.NASFileSystem.value,
        DataMap.Resource_Type.NASShare.value,
        DataMap.Resource_Type.ndmp.value,
        DataMap.Resource_Type.fileset.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.live_mount_job.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.unmout.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes([DataMap.Resource_Type.MySQLInstance.value], resourceType)
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.live_mount_job.value,
        DataMap.Job_type.unmout.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.MySQLClusterInstance.value,
        DataMap.Resource_Type.MySQLDatabase.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.GaussDB_T.value,
        DataMap.Resource_Type.gaussdbTSingle.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.resource_scan.value,
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.archive_import_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.Redis.value,
        DataMap.Resource_Type.FusionComputeVM.value,
        DataMap.Resource_Type.PostgreSQLInstance.value,
        DataMap.Resource_Type.PostgreSQLClusterInstance.value,
        DataMap.Resource_Type.KingBaseInstance.value,
        DataMap.Resource_Type.KingBaseClusterInstance.value,
        DataMap.Resource_Type.OceanBaseCluster.value,
        DataMap.Resource_Type.OceanBaseTenant.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.HCSProject.value,
        DataMap.Resource_Type.openStackProject.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.HCSCloudHost.value,
        DataMap.Resource_Type.openStackCloudServer.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.backup_job.value,
        DataMap.Job_type.restore_job.value,
        DataMap.Job_type.copy_data_job.value,
        DataMap.Job_type.archive_job.value,
        DataMap.Job_type.delete_copy_job.value,
        DataMap.Job_type.copies_verify_job.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (
    includes(
      [
        DataMap.Resource_Type.FusionComputeCNA.value,
        DataMap.Resource_Type.FusionComputeCluster.value
      ],
      resourceType
    )
  ) {
    return includes(
      [
        DataMap.Job_type.resource_protection.value,
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.copyExpired.value
      ],
      item.value
    );
  } else if (includes([DataMap.Resource_Type.vmGroup.value], resourceType)) {
    return includes(
      [
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.groupBackup.value
      ],
      item.value
    );
  } else if (includes([DataMap.Resource_Type.vmGroup.value], resourceType)) {
    return includes(
      [
        DataMap.Job_type.resource_protection_modify.value,
        DataMap.Job_type.groupBackup.value
      ],
      item.value
    );
  }
  return item;
}

export function isDatabaseApp(subType) {
  return includes(
    [
      DataMap.Resource_Type.oracle.value,
      DataMap.Resource_Type.SQLServerDatabase.value,
      DataMap.Resource_Type.SQLServerClusterInstance.value,
      DataMap.Resource_Type.SQLServerInstance.value,
      DataMap.Resource_Type.SQLServerGroup.value,
      DataMap.Resource_Type.MySQL.value,
      DataMap.Resource_Type.MySQLInstance.value,
      DataMap.Resource_Type.MySQLClusterInstance.value,
      DataMap.Resource_Type.MySQLDatabase.value,
      DataMap.Resource_Type.PostgreSQLInstance.value,
      DataMap.Resource_Type.PostgreSQLClusterInstance.value,
      DataMap.Resource_Type.OpenGauss_instance.value,
      DataMap.Resource_Type.OpenGauss_database.value,
      DataMap.Resource_Type.Dameng_singleNode.value,
      DataMap.Resource_Type.Dameng_cluster.value,
      DataMap.Resource_Type.GaussDB_T.value,
      DataMap.Resource_Type.gaussdbTSingle.value,
      DataMap.Resource_Type.DWS_Cluster.value,
      DataMap.Resource_Type.DWS_Database.value,
      DataMap.Resource_Type.DWS_Schema.value,
      DataMap.Resource_Type.DWS_Table.value,
      DataMap.Resource_Type.Redis.value,
      DataMap.Resource_Type.informixInstance.value,
      DataMap.Resource_Type.informixClusterInstance.value,
      DataMap.Resource_Type.tidbCluster.value,
      DataMap.Resource_Type.tidbDatabase.value,
      DataMap.Resource_Type.saphanaDatabase.value,
      DataMap.Resource_Type.AntDBInstance.value,
      DataMap.Resource_Type.AntDBClusterInstance.value
    ],
    subType
  );
}

export function isHideOracleInstanceRestore(
  rowCopy,
  resourceProperties,
  properties
): boolean {
  if (
    !includes(
      [
        DataMap.Resource_Type.oracle.value,
        DataMap.Resource_Type.oracleCluster.value
      ],
      resourceProperties.sub_type
    )
  ) {
    return false;
  }
  const isSnapshotCopy = get(
    resourceProperties,
    'ext_parameters.storage_snapshot_flag',
    false
  );
  return (
    (isString(resourceProperties.version) &&
      resourceProperties.version.substring(0, 2) === '11') ||
    resourceProperties.environment_os_type === DataMap.Os_Type.windows.value ||
    DataMap.CopyData_generatedType.liveMount.value === rowCopy.generated_by ||
    isSnapshotCopy
  );
}

export function isHideOracleMount(data): boolean {
  if (
    !includes(
      [
        DataMap.Resource_Type.oracle.value,
        DataMap.Resource_Type.oracleCluster.value
      ],
      data.sub_type
    )
  ) {
    return false;
  }
  const isSnapshotCopy = get(
    data,
    'ext_parameters.storage_snapshot_flag',
    false
  );
  return (
    data.environment_os_type === DataMap.Os_Type.windows.value || isSnapshotCopy
  );
}

export function isSlaResourceSubType(subType: string): boolean {
  return includes(
    [
      DataMap.Resource_Type.ActiveDirectory.value,
      DataMap.Resource_Type.AntDB.value,
      DataMap.Resource_Type.fileset.value,
      DataMap.Resource_Type.oracle.value,
      DataMap.Resource_Type.oracleCluster.value,
      DataMap.Resource_Type.dbTwoDatabase.value,
      DataMap.Resource_Type.dbTwoTableSet.value,
      DataMap.Resource_Type.ExchangeSingle.value,
      DataMap.Resource_Type.ExchangeGroup.value,
      DataMap.Resource_Type.ExchangeDataBase.value,
      DataMap.Resource_Type.ExchangeEmail.value,
      DataMap.Resource_Type.SQLServerInstance.value,
      DataMap.Resource_Type.SQLServerClusterInstance.value,
      DataMap.Resource_Type.SQLServerGroup.value,
      DataMap.Resource_Type.SQLServerDatabase.value,
      DataMap.Resource_Type.MySQLInstance.value,
      DataMap.Resource_Type.MySQLClusterInstance.value,
      DataMap.Resource_Type.MySQLDatabase.value,
      DataMap.Resource_Type.PostgreSQLInstance.value,
      DataMap.Resource_Type.PostgreSQLClusterInstance.value,
      DataMap.Resource_Type.KingBaseInstance.value,
      DataMap.Resource_Type.KingBaseClusterInstance.value,
      DataMap.Resource_Type.OpenGauss_instance.value,
      DataMap.Resource_Type.OpenGauss_database.value,
      DataMap.Resource_Type.Dameng_singleNode.value,
      DataMap.Resource_Type.Dameng_cluster.value,
      DataMap.Resource_Type.GaussDB_T.value,
      DataMap.Resource_Type.gaussdbTSingle.value,
      DataMap.Resource_Type.DWS_Cluster.value,
      DataMap.Resource_Type.DWS_Schema.value,
      DataMap.Resource_Type.DWS_Table.value,
      DataMap.Resource_Type.Redis.value,
      DataMap.Resource_Type.ClickHouse.value,
      DataMap.Resource_Type.MongodbSingleInstance.value,
      DataMap.Resource_Type.MongodbClusterInstance.value,
      DataMap.Resource_Type.goldendbInstance.value,
      DataMap.Resource_Type.generalDatabase.value,
      DataMap.Resource_Type.virtualMachine.value,
      DataMap.Resource_Type.hostSystem.value,
      DataMap.Resource_Type.clusterComputeResource.value,
      DataMap.Resource_Type.KubernetesNamespace.value,
      DataMap.Resource_Type.KubernetesStatefulset.value,
      DataMap.Resource_Type.FusionCompute.value,
      DataMap.Resource_Type.fusionOne.value,
      DataMap.Resource_Type.HDFSFileset.value,
      DataMap.Resource_Type.HBaseBackupSet.value,
      DataMap.Resource_Type.HiveBackupSet.value,
      DataMap.Resource_Type.ElasticsearchBackupSet.value,
      DataMap.Resource_Type.NASFileSystem.value,
      DataMap.Resource_Type.NASShare.value,
      DataMap.Resource_Type.openStackProject.value,
      DataMap.Resource_Type.openStackCloudServer.value,
      DataMap.Resource_Type.HCSProject.value,
      DataMap.Resource_Type.HCSCloudHost.value,
      DataMap.Resource_Type.informixInstance.value,
      DataMap.Resource_Type.informixClusterInstance.value,
      DataMap.Resource_Type.gaussdbForOpengaussInstance.value,
      DataMap.Resource_Type.lightCloudGaussdbInstance.value,
      DataMap.Resource_Type.lightCloudGaussdbInstance.value,
      DataMap.Resource_Type.OceanBaseCluster.value,
      DataMap.Resource_Type.OceanBaseTenant.value,
      DataMap.Resource_Type.tidbCluster.value,
      DataMap.Resource_Type.tidbDatabase.value,
      DataMap.Resource_Type.tidbTable.value,
      DataMap.Resource_Type.commonShare.value
    ],
    subType
  );
}

export function hiddenDwsFileLevelRestore(data) {
  if (
    !includes(
      [
        DataMap.Resource_Type.DWS_Cluster.value,
        DataMap.Resource_Type.DWS_Schema.value
      ],
      data.resource_sub_type
    )
  ) {
    return false;
  }

  if (data.resource_sub_type === DataMap.Resource_Type.DWS_Cluster.value) {
    const resProperties = JSON.parse(get(data, 'resource_properties', '{}'));
    const physical_fine_grained =
      resProperties?.ext_parameters?.physical_fine_grained ?? true;
    if (!physical_fine_grained) {
      return true;
    }
  }

  const properties = JSON.parse(get(data, 'properties', '{}'));
  const version = get(properties, 'version');
  const backupType = get(data, 'backup_type');

  if (backupType === DataMap.CopyData_Backup_Type.full.value) {
    return compareVersion(version, '8.1.2') === -1;
  } else {
    return compareVersion(version, '8.1.3') === -1;
  }
}

export function getDwsFineGrained(item) {
  if (item.resource_sub_type !== DataMap.Resource_Type.DWS_Cluster.value) {
    return null;
  }
  const resProperties = JSON.parse(item.resource_properties || '{}');
  let isSupportedVersion =
    compareVersion(resProperties?.version, '8.1.0') !== -1;
  return (
    resProperties?.ext_parameters?.physical_fine_grained ?? isSupportedVersion
  );
}

export function getGeneralDatabaseConf(data, restoreType, dataMapService) {
  if (data?.resource_sub_type !== DataMap.Resource_Type.generalDatabase.value) {
    return false;
  }

  const resourceData = JSON.parse(data?.resource_properties || '{}');
  const supportRestore = get(
    JSON.parse(resourceData.extendInfo.scriptConf || '{}'),
    'restore.support'
  );
  const version = get(resourceData, 'version');

  const restoreConf = find(
    supportRestore,
    item =>
      item.restoreType === restoreType &&
      includes(
        item.includeBackupType,
        dataMapService.getLabel('generalDbBackupConfig', data?.backup_type)
      )
  );

  return restoreConf
    ? !(
        (!restoreConf.minVersion && !restoreConf.maxVersion) ||
        (restoreConf.minVersion &&
          !restoreConf.maxVersion &&
          compareVersion(version, restoreConf.minVersion) !== -1) ||
        (!restoreConf.minVersion &&
          restoreConf.maxVersion &&
          compareVersion(restoreConf.maxVersion, version) !== -1) ||
        (restoreConf.minVersion &&
          restoreConf.maxVersion &&
          compareVersion(version, restoreConf.minVersion) !== -1 &&
          compareVersion(restoreConf.maxVersion, version) !== -1)
      )
    : true;
}

// 仅支持纯数字版本号，例如 1.1.0
export function compareVersion(ver1, ver2) {
  const version1 = split(ver1, '.');
  const version2 = split(ver2, '.');
  const len = size(version1) > size(version2) ? size(version1) : size(version2);

  for (let i = 0; i < len; i++) {
    const num1 = get(version1, i, 0);
    const num2 = get(version2, i, 0);

    if (Number(num1) > Number(num2)) {
      return 1;
    } else if (Number(num1) < Number(num2)) {
      return -1;
    }
  }

  return 0;
}

export function defaultWindowTime() {
  return new Date(
    `${new Date().getFullYear()}/${new Date().getMonth() +
      1}/${new Date().getDate()} 00:00:00`
  );
}

export function hiddenHcsUserFileLevelRestore(data, isHcsUser) {
  if (
    includes(
      [
        DataMap.Resource_Type.FusionCompute.value,
        DataMap.Resource_Type.fusionOne.value,
        DataMap.Resource_Type.HCSCloudHost.value,
        DataMap.Resource_Type.openStackCloudServer.value,
        DataMap.Resource_Type.cNwareVm.value,
        DataMap.Resource_Type.HCIVm.value,
        DataMap.Resource_Type.nutanixVm.value,
        DataMap.Resource_Type.APSCloudServer.value,
        DataMap.Resource_Type.hyperVVm.value
      ],
      data.resource_sub_type
    ) &&
    isHcsUser
  ) {
    return true;
  }
  return false;
}

export function hiddenOracleFileLevelRestore(
  rowCopy,
  resourceProperties,
  properties
) {
  if (
    !includes(
      [
        DataMap.Resource_Type.oracle.value,
        DataMap.Resource_Type.oracleCluster.value
      ],
      resourceProperties.sub_type
    )
  ) {
    return false;
  }
  // 生成方式屏蔽
  if (
    includes(
      [
        DataMap.CopyData_generatedType.liveMount.value,
        DataMap.CopyData_generatedType.tapeArchival.value,
        DataMap.CopyData_generatedType.cloudArchival.value
      ],
      rowCopy.generated_by
    )
  ) {
    return true;
  }

  // 按操作系统类型屏蔽
  if (
    includes(
      [DataMap.Os_Type.aix.value],
      resourceProperties.environment_os_type
    )
  ) {
    return true;
  }

  const version = get(resourceProperties, 'version', '');
  const isSnapshotCopy = get(
    resourceProperties,
    'ext_parameters.storage_snapshot_flag',
    false
  );
  /*
   * 屏蔽规则
   * 1.存储快照副本和日志副本
   * 2.暂时不支持oracle12以下的
   * */
  return isSnapshotCopy || compareVersion(version, '12') === -1;
}

/**
 * 函数用于判断oracle能否原位置恢复
 * @param data 原始副本数据
 * @param resourceProperties 副本的resource_properties
 */
export function disableOracleRestoreOriginalLocation(data, resourceProperties) {
  if (
    /*
     * 1. 复制、级联复制不能原位置
     * 2. 源资源不存在
     * */
    !includes(
      [
        DataMap.Resource_Type.oracleCluster.value,
        DataMap.Resource_Type.oracle.value
      ],
      resourceProperties.sub_type
    )
  ) {
    return false;
  }
  return (
    includes(
      [
        DataMap.CopyData_generatedType.replicate.value,
        DataMap.CopyData_generatedType.cascadedReplication.value
      ],
      data.generated_by
    ) ||
    data.is_replicated ||
    data?.resource_status === DataMap.Resource_Status.notExist.value
  );
}

/**
 * 函数用于判断oracle能否新位置恢复
 * @param data 原始副本数据
 * @param properties 副本的properties
 * @param resourceProperties 副本的resource_properties
 */
export function disableOracleRestoreNewLocation(
  data,
  properties,
  resourceProperties
) {
  let osType = '';
  const { sub_type, environment_os_type } = resourceProperties;
  osType = environment_os_type || data?.osType;
  if (
    !includes(
      [
        DataMap.Resource_Type.oracleCluster.value,
        DataMap.Resource_Type.oracle.value
      ],
      resourceProperties.sub_type
    )
  ) {
    return false;
  }
  /*
   * 1. 如果properties中new_loc_restore为false，不能新位置恢复
   * 2. 复制副本只能新位置恢复，复制副本需要禁用新位置恢复时，直接将操作->更多->恢复置灰
   * */
  return (
    !!data.storage_snapshot_flag && !get(properties, 'new_loc_restore', true)
  );
}

export function isIncompleteOracleCopy(
  data,
  properties,
  sub_type,
  resourceProperties?
): boolean {
  if (
    !includes(
      [
        DataMap.Resource_Type.oracle.value,
        DataMap.Resource_Type.oracleCluster.value
      ],
      sub_type
    )
  ) {
    return false;
  }
  return get(properties, 'canRestore', true) === false;
}

export function autoTableScroll(virtualScroll, height, dataTable?, cdr?) {
  window.addEventListener('resize', () => {
    virtualScroll.getScrollParam(
      height,
      Page_Size_Options.Three,
      Table_Size.Default
    );
    if (cdr) {
      cdr.detectChanges();
    }
    if (dataTable) {
      dataTable.setTableScroll(virtualScroll.scrollParam);
    }
  });
}

export function getMultiHostOps(resource, isAgentList?) {
  return filter(resource, item => {
    const val = isAgentList ? item : item.environment;
    const connection = val?.extendInfo?.connection_result;
    const target = JSON.parse(connection || '{}');
    return some(
      target,
      item =>
        item.link_status ===
        Number(DataMap.resource_LinkStatus_Special.normal.value)
    );
  });
}

export function extendSummaryCopiesParams(item) {
  if (!item) {
    return;
  }
  assign(item, {
    resource_id: item.resourceId,
    resource_name: item.resourceName,
    resource_location: item.resourceLocation,
    resource_environment_ip: item.resourceEnvironmentIp,
    resource_environment_name: item.resourceEnvironmentName,
    resource_properties: item.resourceProperties,
    resource_sub_type: item.resourceSubType,
    resource_type: item.resourceType,
    resource_status: item.resourceStatus,
    sla_name: item.slaName
  });
}

// 无效副本禁用删除以外按钮（除openStack、flex、fc、hcs、阿里云无效副本可以强制恢复）
export function disableValidCopyBtn(data, properties) {
  return (
    data.status === DataMap.copydata_validStatus.invalid.value &&
    properties?.isMemberDeleted === 'true' &&
    !includes(
      [
        DataMap.Resource_Type.FusionCompute.value,
        DataMap.Resource_Type.fusionOne.value,
        DataMap.Resource_Type.KubernetesStatefulset.value,
        DataMap.Resource_Type.HCSCloudHost.value,
        DataMap.Resource_Type.openStackCloudServer.value,
        DataMap.Resource_Type.APSCloudServer.value,
        DataMap.Resource_Type.cNwareVm.value,
        DataMap.Resource_Type.HCIVm.value,
        DataMap.Resource_Type.nutanixVm.value
      ],
      data.resource_sub_type
    )
  );
}

// openstack副本里没有系统盘不能做新建虚拟机恢复
export function disableOpenstackVmRestore(data, properties) {
  return (
    data.resource_sub_type ===
      DataMap.Resource_Type.openStackCloudServer.value &&
    !isEmpty(properties?.volList) &&
    isEmpty(
      find(
        properties?.volList,
        vol =>
          vol.bootable === 'true' &&
          vol.attachments &&
          includes(vol.attachments[0]?.device, 'da')
      )
    )
  );
}

// 非集中式和pacific底座的以外的存储接入的云主机不支持保护备份
export function enableAllFunc(diskInfo) {
  const enableType = ['FusionStorage', 'OceanStor', 'Dorado'];
  return every(diskInfo, item =>
    some(enableType, v => item.storageType.indexOf(v) !== -1)
  );
}

// 屏蔽部分应用类型
export function filterApplication(item, appUtilsService) {
  let applications = get(item, 'applications', []);
  let excludeApp = [];
  let includeApp = [];

  if (appUtilsService.isDecouple) {
    excludeApp.push(DataMap.Resource_Type.NASFileSystem.value);
  }

  if (appUtilsService.isDistributed) {
    includeApp = includeApp.concat(E6000SupportAppValue);
    const hasOpenGauss = find(applications, { appDesc: 'CMDB/openGauss' });
    set(hasOpenGauss, 'appDesc', 'CMDB');
    const hasInformix = find(applications, { appDesc: 'Informix/Gbase 8s' });
    set(hasInformix, 'appDesc', 'Gbase 8s');
  }

  // 服务化屏蔽应用
  if (appUtilsService?.isHcsUser) {
    excludeApp.push(
      DataMap.Resource_Type.lightCloudGaussdbInstance.value,
      DataMap.Resource_Type.openStackCloudServer.value,
      DataMap.Resource_Type.kubernetesClusterCommon.value
    );
  }

  const opElements = new Set<string>();
  excludeApp.forEach(app => {
    app.split(',').forEach(element => opElements.add(element));
  });

  includeApp.forEach(app => {
    app.split(',').forEach(element => opElements.add(element));
  });
  applications = applications.filter(item => {
    const apps = item.appValue.split(',');
    if (size(excludeApp)) {
      return !apps.some(element => opElements.has(element));
    }

    if (size(includeApp)) {
      return apps.some(element => opElements.has(element));
    }

    return true;
  });
  return applications;
}

export function isJson(str: string): boolean {
  if (typeof str == 'string') {
    try {
      var obj = JSON.parse(str);
      if (typeof obj == 'object' && obj) {
        return true;
      } else {
        return false;
      }
    } catch (e) {
      return false;
    }
  }
  return false;
}

// 侦测报告非文件系统应用类型
export function isNotFileSystem(appType): boolean {
  return includes([0x02, 0x03, 0x07, 0x08, 0x09, 0x10, 0x12], appType);
}

// 获取资源的标签数据
export function getLabelList(item) {
  let hoverList = [];
  hoverList = item?.labelList?.map(v => {
    return {
      ...v,
      label: v.name
    };
  });
  let showList = hoverList;
  if (size(hoverList) > 2) {
    const num = hoverList.length - 2;
    showList = cloneDeep(hoverList).slice(0, 2);
    showList.push({ uuid: '-1', label: `+${num}` });
  }
  return { showList, hoverList };
}

// 增加标签参数
export function extendParams(conditions, params) {
  if (!!params) {
    assign(conditions, params);
  }
  return conditions;
}

export function getFileIcon(item) {
  if (item.type === RestoreFileType.Directory) {
    return 'aui-icon-directory';
  }
  if (item.type === RestoreFileType.Link) {
    return 'aui-icon-link';
  }
  return 'aui-icon-file';
}

// 构造浏览节点
export function extendNodeParams(node, item) {
  item.name = item.path;
  item.nodeName = item.path;
  item.label = item.path;
  item.path =
    node.path === '/'
      ? `${node.path}${node.nodeName}`
      : `${node.path}/${node.nodeName}`;
  item.absolutePath =
    item.path === '/'
      ? `${item.path}${item.nodeName}`
      : `${item.path}/${item.nodeName}`;
  item.isLeaf = item.type !== RestoreFileType.Directory;
  item.children = item.type === RestoreFileType.Directory ? [] : null;
  item.contentToggleIcon = getFileIcon(item);
  item.hidden = item.type !== RestoreFileType.Directory;
  return item;
}

// 构造文件系统浏览节点
export function extendFileSystemNodeParams(item) {
  item.name = item.path;
  item.label = item.path;
  item.rootPath =
    item.parentPath === '/'
      ? `${item.parentPath}${item.path}`
      : `${item.parentPath}/${item.path}`;
  item.isLeaf = item.type !== RestoreFileType.Directory;
  item.children = item.type === RestoreFileType.Directory ? [] : null;
  item.contentToggleIcon = getFileIcon(item);
  item.hidden = item.type !== RestoreFileType.Directory;
  return item;
}

// sqlserver日志副本/差异副本的手动归档入口要屏蔽
export function hideSqlserverArchive(data) {
  return (
    includes(
      [
        DataMap.Resource_Type.SQLServerDatabase.value,
        DataMap.Resource_Type.SQLServerClusterInstance.value,
        DataMap.Resource_Type.SQLServerInstance.value,
        DataMap.Resource_Type.SQLServerGroup.value
      ],
      data?.resource_sub_type
    ) &&
    includes(
      [
        DataMap.CopyData_Backup_Type.log.value,
        DataMap.CopyData_Backup_Type.diff.value
      ],
      data?.source_copy_type
    )
  );
}

// sqlserver日志副本保留策略设置入口要屏蔽
export function hideSqlserverRetention(data) {
  return (
    includes(
      [
        DataMap.Resource_Type.SQLServerDatabase.value,
        DataMap.Resource_Type.SQLServerClusterInstance.value,
        DataMap.Resource_Type.SQLServerInstance.value,
        DataMap.Resource_Type.SQLServerGroup.value
      ],
      data?.resource_sub_type
    ) &&
    includes([DataMap.CopyData_Backup_Type.log.value], data?.source_copy_type)
  );
}

// 获取深浅模式
export function getAppTheme(i18n): any {
  if (
    includes(
      [
        DataMap.Deploy_Type.cloudbackup.value,
        DataMap.Deploy_Type.cloudbackup2.value,
        DataMap.Deploy_Type.hyperdetect.value,
        DataMap.Deploy_Type.cyberengine.value
      ],
      i18n.get('deploy_type')
    )
  ) {
    return ThemeEnum.light;
  }
  const storageTheme = localStorage.getItem('app_theme');
  if (storageTheme === ThemeEnum.auto) {
    const prefers =
      window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)');
    return prefers?.matches ? ThemeEnum.dark : ThemeEnum.light;
  }
  return storageTheme || ThemeEnum.light;
}

// 副本状态过滤项
export function getCopyStatusFilterOptions(
  copyStatusOptions,
  childResourceType
) {
  // 导入副本
  if (
    !!size(
      intersection([DataMap.Resource_Type.ImportCopy.value], childResourceType)
    )
  ) {
    return filter(copyStatusOptions, item =>
      includes(
        [
          DataMap.copydata_validStatus.normal.value,
          DataMap.copydata_validStatus.invalid.value,
          DataMap.copydata_validStatus.deleting.value
        ],
        item.value
      )
    );
  }

  if (
    !!size(
      intersection(
        [
          DataMap.Resource_Type.HCSCloudHost.value,
          DataMap.Resource_Type.openStackCloudServer.value,
          DataMap.Resource_Type.dbTwoDatabase.value,
          DataMap.Resource_Type.FusionCompute.value,
          DataMap.Resource_Type.fusionOne.value,
          DataMap.Resource_Type.KubernetesStatefulset.value,
          DataMap.Resource_Type.APSCloudServer.value,
          DataMap.Resource_Type.hyperVVm.value,
          DataMap.Resource_Type.nutanixVm.value
        ],
        childResourceType
      )
    )
  ) {
    return filter(copyStatusOptions, item =>
      includes(
        [
          DataMap.copydata_validStatus.normal.value,
          DataMap.copydata_validStatus.invalid.value,
          DataMap.copydata_validStatus.deleting.value,
          DataMap.copydata_validStatus.verifying.value,
          DataMap.copydata_validStatus.deleteFailed.value
        ],
        item.value
      )
    );
  }

  // 支持即时挂载和副本校验
  if (
    !!size(
      intersection(childResourceType, [DataMap.Resource_Type.cNwareVm.value, DataMap.Resource_Type.HCIVm.value])
    )
  ) {
    return filter(copyStatusOptions, item =>
      includes(
        [
          DataMap.copydata_validStatus.normal.value,
          DataMap.copydata_validStatus.invalid.value,
          DataMap.copydata_validStatus.deleting.value,
          DataMap.copydata_validStatus.verifying.value,
          DataMap.copydata_validStatus.mounting.value,
          DataMap.copydata_validStatus.unmounting.value,
          DataMap.copydata_validStatus.mounted.value,
          DataMap.copydata_validStatus.deleteFailed.value
        ],
        item.value
      )
    );
  }

  // 支持即时挂载
  if (
    !!size(
      intersection(childResourceType, [
        DataMap.Resource_Type.fileset.value,
        DataMap.Resource_Type.NASShare.value,
        DataMap.Resource_Type.NASFileSystem.value,
        DataMap.Resource_Type.oracle.value,
        DataMap.Resource_Type.MySQLDatabase.value,
        DataMap.Resource_Type.tdsqlInstance.value,
        DataMap.Resource_Type.virtualMachine.value,
        DataMap.Resource_Type.volume.value
      ])
    )
  ) {
    return filter(copyStatusOptions, item =>
      includes(
        [
          DataMap.copydata_validStatus.normal.value,
          DataMap.copydata_validStatus.invalid.value,
          DataMap.copydata_validStatus.deleting.value,
          DataMap.copydata_validStatus.mounting.value,
          DataMap.copydata_validStatus.unmounting.value,
          DataMap.copydata_validStatus.mounted.value,
          DataMap.copydata_validStatus.deleteFailed.value
        ],
        item.value
      )
    );
  }

  // 通用共享
  if (
    !!size(
      intersection([DataMap.Resource_Type.commonShare.value], childResourceType)
    )
  ) {
    return filter(copyStatusOptions, item =>
      includes(
        [
          DataMap.copydata_validStatus.normal.value,
          DataMap.copydata_validStatus.invalid.value,
          DataMap.copydata_validStatus.deleting.value,
          DataMap.copydata_validStatus.deleteFailed.value,
          DataMap.copydata_validStatus.sharing.value,
          DataMap.copydata_validStatus.downloading.value
        ],
        item.value
      )
    );
  }

  return filter(copyStatusOptions, item =>
    includes(
      [
        DataMap.copydata_validStatus.normal.value,
        DataMap.copydata_validStatus.invalid.value,
        DataMap.copydata_validStatus.deleting.value,
        DataMap.copydata_validStatus.deleteFailed.value
      ],
      item.value
    )
  );
}

// 文件集归档存储副本已索引后可以再继续索引
export function isIndexedFilesetCLoudArchival(data) {
  return (
    includes([DataMap.CopyData_fileIndex.indexed.value], data.indexed) &&
    includes([DataMap.Resource_Type.fileset.value], data.resource_sub_type) &&
    includes(
      [DataMap.CopyData_generatedType.cloudArchival.value],
      data.generated_by
    )
  );
}

export function getCommonRestoreLabel(data, i18n) {
  const restoreLabelBySubType = {
    [DataMap.Resource_Type.HCSCloudHost.value]: 'common_restoring_disks_label',
    [DataMap.Resource_Type.ActiveDirectory.value]:
      'common_system_status_restore_label',
    [DataMap.Resource_Type.oraclePDB.value]: 'common_pdb_set_restore_label'
  };
  return i18n.get(
    get(restoreLabelBySubType, data.resource_sub_type, 'common_restore_label')
  );
}

export function filterVersion(hostArray, verifyStatus, type?) {
  if (type === 'openstack') {
    return hostArray.filter(item => !startsWith(item?.version, '1.3'));
  }
  if (includes([DataMap.HCSCopyDataVerifyStatus.Invalid.value], verifyStatus)) {
    return hostArray.filter(item => !startsWith(item?.version, '1.3'));
  }
  return hostArray;
}

// 判断worm相关的操作是否需要展示或调用
export function isHideWorm(data, i18n) {
  const notSupportWorm = includes(
    [
      DataMap.Deploy_Type.cloudbackup2.value,
      DataMap.Deploy_Type.cloudbackup.value,
      DataMap.Deploy_Type.hyperdetect.value,
      DataMap.Deploy_Type.cyberengine.value,
      DataMap.Deploy_Type.e6000.value
    ],
    i18n.get('deploy_type')
  );
  return (
    notSupportWorm ||
    (includes(
      [DataMap.Resource_Type.ImportCopy.value],
      data.resource_sub_type
    ) &&
      data.generated_by === DataMap.CopyData_generatedType.download.value) ||
    includes(
      [
        DataMap.CopyData_generatedType.tapeArchival.value,
        DataMap.CopyData_generatedType.cloudArchival.value
      ],
      data.generated_by
    ) ||
    includes([DataMap.Resource_Type.commonShare.value, DataMap.Resource_Type.HCIVm.value], data.resource_sub_type)
  );
}

// 批量禁用不能选择超过100条
export function disableDeactiveProtectionTips(datas: any[], i18n): string {
  return datas.length > CommonConsts.DEACTIVE_PROTECTION_MAX
    ? i18n.get('protection_max_deactivate_protection_label')
    : '';
}

/**
 *
 * @param self
 * @param currentBootType 当前boot方式
 * @param rowCopyBootType 副本中的boot方式
 * @param emptyKey type为空时的提示
 * @param notSameKey type不相同时的提示
 */
export function getBootTypeWarnTipByType(
  self,
  currentBootType,
  rowCopyBootType,
  emptyKey = 'protection_vm_restore_boot_confirm_label',
  notSameKey = 'protection_vm_restore_boot_label'
) {
  if (isEmpty(currentBootType) || isEmpty(rowCopyBootType)) {
    self.bootOptionsWarnTip = self.i18n.get(emptyKey);
  } else if (currentBootType !== rowCopyBootType) {
    self.bootOptionsWarnTip = self.i18n.get(notSameKey);
  } else {
    self.bootOptionsWarnTip = '';
  }
}

/**
 *
 * @param attachmentPath 挂载路径
 * @param bootable 引导选项
 * @returns 是否是系统盘
 */
export function isOpenstackSystemDisk(
  attachmentPath: string,
  bootable: string
): string {
  return `${bootable === DataMap.Disk_Mode.true.value &&
    includes(attachmentPath, 'da')}`;
}

/**
 * @param appUtilsService
 * @param data 副本数据
 * @param isAll 是否屏蔽所有应用
 * @returns 是否隐藏
 */
export function hideE6000Func(appUtilsService, data, isAll) {
  if (
    appUtilsService.isDistributed &&
    includes(
      [DataMap.CopyData_generatedType.replicate.value],
      data.generated_by
    )
  ) {
    if (!isAll) {
      return includes(
        [
          // 虚拟化
          ApplicationType.Vmware,
          ApplicationType.FusionCompute,
          ApplicationType.FusionOne,
          // 文件系统
          ApplicationType.Fileset,
          ApplicationType.NASShare,
          //云
          ApplicationType.OpenStack,
          ApplicationType.HCSCloudHost
        ],
        data.resource_sub_type
      );
    }
    return true;
  }
  return false;
}

export function getAgentEndpoint(item): string {
  return MultiCluster.isMulti &&
    item.extendInfo?.scenario === DataMap.proxyHostType.builtin.value &&
    item.extendInfo?.agentIpList
    ? item.extendInfo?.agentIpList
    : item.endpoint;
}

export function getAgentFromChildren(dependenciesChilden: any[]): any[] {
  const agents = [];
  each(dependenciesChilden, (child: any) => {
    if (isArray(child.dependencies?.agents)) {
      agents.push(...child.dependencies?.agents);
    } else if (isArray(child.dependencies?.hosts)) {
      agents.push(...child.dependencies?.hosts);
    }
  });
  // 去重
  return uniqBy(agents, 'uuid');
}

export function getOceanBaseAgents(resource): any[] {
  const agents = [];
  if (isArray(resource.dependencies?.clientAgents)) {
    agents.push(...resource.dependencies?.clientAgents);
  }
  if (isArray(resource.dependencies?.serverAgents)) {
    agents.push(...resource.dependencies?.serverAgents);
  }
  if (
    isJson(resource.extendInfo?.clientAgents) &&
    isArray(JSON.parse(resource.extendInfo?.clientAgents))
  ) {
    agents.push(...JSON.parse(resource.extendInfo?.clientAgents));
  }
  if (
    isJson(resource.extendInfo?.serverAgents) &&
    isArray(JSON.parse(resource.extendInfo?.serverAgents))
  ) {
    agents.push(...JSON.parse(resource.extendInfo?.serverAgents));
  }
  return uniqBy(agents, 'uuid');
}

/**
 *
 * @param resource 资源
 * @param key 需要获取的属性key，默认uuid
 * @returns
 */
export function getResourceAgent(resource, key = 'uuid'): string {
  if (!resource) {
    return '';
  }

  const resAgents = isJson(resource.extendInfo?.resAgents)
    ? JSON.parse(resource.extendInfo.resAgents)
    : [];

  const resChildren = isJson(resource.extendInfo?.resChildren)
    ? JSON.parse(resource.extendInfo?.resChildren)
    : [];

  if (!isEmpty(resAgents) && isArray(resAgents)) {
    return map(resAgents, key).join(', ');
  }

  if (!isEmpty(resChildren) && isArray(resChildren)) {
    return map(getAgentFromChildren(resChildren), key).join(', ');
  }

  // dependencies agents处理
  if (
    !isEmpty(resource.dependencies?.agents) &&
    isArray(resource.dependencies?.agents)
  ) {
    const agents = resource.dependencies?.agents;
    return map(agents, key).join(', ');
  }

  // dependencies children处理
  if (
    !isEmpty(resource.dependencies?.children) &&
    isArray(resource.dependencies?.children)
  ) {
    const agents = getAgentFromChildren(resource.dependencies?.children);
    return map(agents, key).join(', ');
  }

  // dependencies hosts处理
  if (
    !isEmpty(resource.dependencies?.hosts) &&
    isArray(resource.dependencies?.hosts)
  ) {
    const agents = resource.dependencies?.hosts;
    return map(agents, key).join(', ');
  }

  //dependencies clusterAgent处理
  if (
    !isEmpty(resource.dependencies?.clusterAgent) &&
    isArray(resource.dependencies?.clusterAgent)
  ) {
    const agents = resource.dependencies?.clusterAgent;
    return map(agents, key).join(', ');
  }

  const clusterAgents = isJson(resource.extendInfo?.clusterAgent)
    ? JSON.parse(resource.extendInfo?.clusterAgent)
    : [];
  if (!isEmpty(clusterAgents) && isArray(clusterAgents)) {
    return map(clusterAgents, key).join(', ');
  }

  // oceanbase特殊处理
  if (
    includes(
      [
        DataMap.Resource_Type.OceanBaseCluster.value,
        DataMap.Resource_Type.OceanBaseTenant.value
      ],
      resource.subType
    )
  ) {
    const agents = getOceanBaseAgents(resource);
    if (!isEmpty(agents)) {
      return map(agents, key).join(', ');
    }
  }

  return resource.environment ? resource.environment[key] : '';
}

export function extendCustomAgent(resource) {
  if (!resource) {
    return;
  }
  assign(resource, {
    customAgentId: getResourceAgent(resource, 'uuid'),
    customAgentName: getResourceAgent(resource, 'name')
  });
}

// windows操作系统oracle表级恢复屏蔽
export function hiddenOracleTableLevelRestore(resource) {
  if (
    !resource ||
    !includes(
      [
        DataMap.Resource_Type.oracle.value,
        DataMap.Resource_Type.oracleCluster.value
      ],
      resource.sub_type
    )
  ) {
    return false;
  }
  return resource.environment_os_type === DataMap.Os_Type.windows.value;
}

/**
 *
 * @param copy 副本
 * @param modal 窗口
 * @returns 删除副本参数
 */
export function getDeleteCopyParams(copy, modal?) {
  const params = {
    copyId: copy.uuid
  };
  if (modal) {
    assign(params, {
      isForced: get(modal, 'contentInstance.forciblyDeleteCopy', null)
    });
  }
  // 多集群环境
  if (MultiCluster.isMulti && copy.device_esn) {
    assign(params, {
      memberEsn: copy.device_esn
    });
  }
  return params;
}

export function isVersionLessThan1_7_0(version) {
  // 提取前两个数字部分，忽略后面的内容
  const match = version?.match(/^(\d+\.?\d*)/);
  if (!match) return false;

  // 将匹配到的部分按点分割，转换成数组
  const parts = match[1].split('.').map(Number);

  // 目标版本 [1, 7]
  const target = [1, 7];

  // 只比较前两个数字
  for (let i = 0; i < Math.min(parts.length, target.length); i++) {
    if (parts[i] < target[i]) return true;
    if (parts[i] > target[i]) return false;
  }

  // 如果前两个都相等，那么视为等于或更高（根据业务逻辑决定）
  return false;
}

export function getLinkStatus(item) {
  // 临时赋值一个减少长度
  const statusMap = DataMap.resource_LinkStatus_Special;
  if (
    !MultiCluster.isMulti ||
    ![Number(statusMap.normal.value), Number(statusMap.offline.value)].includes(
      item.link_status
    )
  ) {
    return item.link_status;
  }

  if (MultiCluster.isMulti) {
    const connection = item?.extendInfo?.connection_result;
    const target = JSON.parse(connection || '{}');
    if (isEmpty(target)) {
      return item.link_status;
    }

    const isOnline = !!some(
      target,
      item => item.link_status === Number(statusMap.normal.value)
    );
    return isOnline
      ? Number(statusMap.normal.value)
      : Number(statusMap.offline.value);
  }
}

/**
 * 将 IPv4 点分十进制字符串转为 32 位整数
 * @param ip
 * @returns number
 */
function ipv4ToNumber(ip: string): number {
  const parts = ip.split('.').map(Number);
  return (parts[0] << 24) + (parts[1] << 16) + (parts[2] << 8) + parts[3];
}

/**
 * 将 IPv6 字符串转为 [high, low] 数组（每个为 32 位整数，共 64 位）
 * 使用 2 个 number 模拟 128 位整数（高 64 位 + 低 64 位）
 * @param ip
 * @returns [high: number, low: number]
 */
function ipv6ToNumberArray(ip: string): [number, number] {
  // 补全 :: 为 8 段
  const expanded = ip.replace(/::/g, ':0:0:0:0:0:0:0:').split(':');
  const parts = Array(8)
    .fill('0')
    .map((_, i) => expanded[i] || '0');

  let high = 0; // 高 64 位（前 4 段）
  let low = 0; // 低 64 位（后 4 段）

  for (let i = 0; i < 8; i++) {
    const val = parseInt(parts[i], 16);
    if (i < 4) {
      high = (high << 16) | val;
    } else {
      low = (low << 16) | val;
    }
  }

  return [high, low];
}

function maskToCidr(mask: string): number | null {
  const num = ipv4ToNumber(mask);
  let count = 0;

  // 统计连续的 1 的个数（从高位开始）
  for (let i = 31; i >= 0; i--) {
    if ((num >> i) & 1) {
      count++;
    } else {
      break;
    }
  }

  // 全 0 或全 1
  if (count === 0 || count === 32) {
    return count;
  }

  // ✅ 正确判断：后缀是否全为 0
  const bitsAfter = 32 - count;
  const maskAfter = (1 << bitsAfter) - 1; // 低 bitsAfter 位全为 1
  const remainder = num & maskAfter;

  if (remainder !== 0) {
    return null; // 非法掩码：1 不连续
  }

  return count;
}

function isValidIpv4(ip: string): boolean {
  const regex = /^(\d{1,3}\.){3}\d{1,3}$/;
  if (!regex.test(ip)) return false;
  return ip.split('.').every(part => {
    const n = parseInt(part, 10);
    return n >= 0 && n <= 255;
  });
}

function isValidIpv6(ip: string): boolean {
  const regex = CommonConsts.REGEX.ipv6;
  return regex.test(ip);
}

/**
 * 判断两个 IP 地址和子网掩码是否在不同网段（兼容低版本 JS，无需 BigInt）
 *
 * @param ip1 - 第一个 IP（IPv4 或 IPv6）
 * @param mask1 - 第一个子网掩码（IPv4 用点分十进制；IPv6 用 CIDR 数字）
 * @param ip2 - 第二个 IP（IPv4 或 IPv6）
 * @param mask2 - 第二个子网掩码（IPv4 用点分十进制；IPv6 用 CIDR 数字）
 * @returns true 表示不同网段，false 表示相同网段
 */
export function areDifferentSubnets(
  ip1: string,
  mask1: string,
  ip2: string,
  mask2: string
): boolean {
  if (!ip1 || !mask1 || !ip2 || !mask2) {
    return false;
  }

  const isIPv4_1 = isValidIpv4(ip1);
  const isIPv4_2 = isValidIpv4(ip2);

  // 如果协议类型不同，直接视为不同网段
  if (isIPv4_1 !== isIPv4_2) {
    return true;
  }

  const isIpv4 =
    isValidIpv4(ip1) &&
    isValidIpv4(ip2) &&
    isValidIpv4(mask1) &&
    isValidIpv4(mask2);
  const isIpv6 =
    isValidIpv6(ip1) &&
    isValidIpv6(ip2) &&
    /^\d+$/.test(mask1) &&
    /^\d+$/.test(mask2);

  if (!isIpv4 && !isIpv6) {
    return false;
  }

  if (isIpv4) {
    const cidr1 = maskToCidr(mask1);
    const cidr2 = maskToCidr(mask2);
    if (cidr1 === null || cidr2 === null) {
      return false;
    }

    const ipNum1 = ipv4ToNumber(ip1);
    const ipNum2 = ipv4ToNumber(ip2);

    const network1 = ipNum1 & ~((1 << (32 - cidr1)) - 1);
    const network2 = ipNum2 & ~((1 << (32 - cidr2)) - 1);

    return network1 !== network2;
  }

  if (isIpv6) {
    const cidr1 = parseInt(mask1, 10);
    const cidr2 = parseInt(mask2, 10);

    if (
      isNaN(cidr1) ||
      isNaN(cidr2) ||
      cidr1 < 0 ||
      cidr1 > 128 ||
      cidr2 < 0 ||
      cidr2 > 128
    ) {
      return false;
    }

    const [high1, low1] = ipv6ToNumberArray(ip1);
    const [high2, low2] = ipv6ToNumberArray(ip2);

    const shift1 = 128 - cidr1;
    const shift2 = 128 - cidr2;

    let mask1High = 0;
    let mask1Low = 0;
    let mask2High = 0;
    let mask2Low = 0;

    // 构建 IP1 的掩码
    if (shift1 > 64) {
      const bits = shift1 - 64;
      mask1Low = ~((1 << bits) - 1) >>> 0;
    } else if (shift1 > 0) {
      const highBits = 64 - shift1;
      mask1High = ~((1 << highBits) - 1) >>> 0;
      mask1Low = ~((1 << shift1) - 1) >>> 0;
    } else {
      mask1High = 0xffffffff >>> 0;
      mask1Low = 0xffffffff >>> 0;
    }

    // 构建 IP2 的掩码
    if (shift2 > 64) {
      const bits = shift2 - 64;
      mask2Low = ~((1 << bits) - 1) >>> 0;
    } else if (shift2 > 0) {
      const highBits = 64 - shift2;
      mask2High = ~((1 << highBits) - 1) >>> 0;
      mask2Low = ~((1 << shift2) - 1) >>> 0;
    } else {
      mask2High = 0xffffffff >>> 0;
      mask2Low = 0xffffffff >>> 0;
    }

    // 应用掩码
    const net1High = high1 & mask1High;
    const net1Low = low1 & mask1Low;

    const net2High = high2 & mask2High;
    const net2Low = low2 & mask2Low;

    return net1High === net2High && net1Low === net2Low;
  }

  return false;
}
