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
  Component,
  OnDestroy,
  OnInit,
  TemplateRef,
  ViewChild
} from '@angular/core';
import {
  FormBuilder,
  FormControl,
  FormGroup,
  ValidatorFn,
  AbstractControl
} from '@angular/forms';
import { MessageService, OptionItem, DatatableComponent } from '@iux/live';
import {
  AppService,
  BaseUtilService,
  CAPACITY_UNIT,
  CommonConsts,
  DataMap,
  DataMapService,
  I18NService,
  ProtectedResourceApiService,
  ResourceDetailType,
  ResourceType,
  RestoreApiV2Service,
  RestoreV2LocationType,
  RestoreV2Type,
  StorageLocation,
  isJson,
  getBootTypeWarnTipByType
} from 'app/shared';
import {
  TableCols,
  TableConfig,
  TableData
} from 'app/shared/components/pro-table';
import { AppUtilsService } from 'app/shared/services/app-utils.service';
import {
  assign,
  cloneDeep,
  defer,
  differenceBy,
  each,
  every,
  filter,
  find,
  first,
  get,
  includes,
  isArray,
  isEmpty,
  isNumber,
  map,
  omit,
  pick,
  reject,
  set,
  size,
  trim,
  values,
  chain,
  uniqBy,
  reduce
} from 'lodash';
import { Observable, Observer, Subject, switchMap, takeUntil } from 'rxjs';
import { DISK_TYPE_CONFIG, RESOURCE_CONFIG } from './constant';

@Component({
  selector: 'aui-hci-restore',
  templateUrl: './hci-restore.component.html',
  styleUrls: ['./hci-restore.component.less']
})
export class HCIRestoreComponent implements OnInit, OnDestroy {
  pageIndex = CommonConsts.PAGE_START;
  pageSize = CommonConsts.PAGE_SIZE_SMALL;
  total = CommonConsts.PAGE_TOTAL;
  sizeOptions = [10];
  rowCopy;
  restoreType;
  _isEmpty = isEmpty;
  isDiskRestore = false;
  formGroup: FormGroup;
  restoreLocationType = RestoreV2LocationType;
  restoreV2Type = RestoreV2Type;
  storageLocation = StorageLocation;
  unitconst = CAPACITY_UNIT;
  dataMap = DataMap;
  restoreToNewLocationOnly = false;
  restoreToSameLocationOnly = false;
  isDencrypted = false;
  recoveryDiskTableConfig: TableConfig;
  recoveryDiskTableData: TableData;
  originDiskTableConfig: TableConfig;
  originDiskTableData: TableData;
  networkTableConfig: TableConfig;
  networkTableData: TableData;
  irDiskTableConfig: TableConfig;
  storageTableConfig: TableConfig;
  selection: [];
  CopyDataVerifyStatus = DataMap.HCSCopyDataVerifyStatus;
  verifyStatus;
  copyVerifyDisableLabel;
  targetDisksOptions = [];
  cacheSelectedDisk = [];

  targetDatastoreOptions = [];
  cacheSelectedDatastore = [];
  originalDatastoreOptions = [];

  targetPortGroupOptions = [];
  cachePortGroupOptions = [];
  storageTagOptions = []; // 存储性能标签
  storageOptions = []; // 存储列表
  isNutanix = false;
  isHCI = false;
  resourceProperties;
  properties; // 副本properties
  rowCopyBootType; // 副本中记录的bootType，有可能为空
  originLocation;
  serverTreeData = [];
  proxyOptions = [];
  EXIST_DISK = '1';
  NEW_DISK = '2';
  NFS_STORAGE_TYPE = 3; // nfs存储只能选择精简置备
  bootOptionsWarnTip: string; // 引导选项不一致提示
  originTargetDiskNameOptions: OptionItem[] = Array.from(
    { length: 16 },
    (_, index) => ({
      label: `ide${index}`,
      value: `ide${index}`,
      isLeaf: true
    })
  ); // 磁盘名称列表
  cacheSelectedDiskName = [];
  targetDiskNameOptions: OptionItem[] = [];
  typeOptions: OptionItem[] = [
    {
      label: this.i18n.get('protection_recovery_exist_disk_label'),
      value: this.EXIST_DISK,
      isLeaf: true
    },
    {
      label: this.i18n.get('protection_recovery_new_disk_label'),
      value: this.NEW_DISK,
      isLeaf: true
    }
  ];
  preallocationOptions = this.dataMapService
    .toArray('preallocationType')
    .filter(item => {
      return (item.isLeaf = true);
    });
  offPreallocationOptions = this.dataMapService
    .toArray('preallocationType')
    .filter(item => {
      item.isLeaf = true;
      return includes([DataMap.preallocationType.off.value], item.value);
    });
  nameMaxLength = 128;
  nameErrorTip = {
    ...this.baseUtilService.requiredErrorTip,
    invalidName: this.i18n.get('common_bongding_port_name_tips_label'),
    invalidMaxLength: this.i18n.get('common_valid_maxlength_label', [128])
  };
  targetServerErrorTip = {
    ...this.baseUtilService.requiredErrorTip,
    osTypeErrorTip: this.i18n.get('protection_hci_restore_ostype_help_label')
  };
  storageTagErrorTip = {
    ...this.baseUtilService.requiredErrorTip
  };
  networkHelpLabel = this.i18n.get(
    'protection_cnware_restore_network_help_label',
    [ResourceType.CNWARE]
  );

  // 搜索之前保持原来的数据
  originalTreeData = [];
  // 搜索关键字
  searchVmKey: string;
  currentSearchKey: string;
  searchTrigger$ = new Subject<string>();
  destroy$ = new Subject();

  valid$ = new Subject<boolean>();

  @ViewChild('datastoreTpl', { static: true }) datastoreTpl: TemplateRef<any>;
  @ViewChild('targetDiskTpl', { static: true }) targetDiskTpl: TemplateRef<any>;
  @ViewChild('sizeTpl', { static: true }) sizeTpl: TemplateRef<any>;
  @ViewChild('recoveryTypeTpl', { static: true }) recoveryTypeTpl: TemplateRef<
    any
  >;
  @ViewChild('portGroupTpl', { static: true }) portGroupTpl: TemplateRef<any>;
  @ViewChild('targetIpTpl', { static: true }) targetIpTpl: TemplateRef<any>;
  @ViewChild('targetIpHeaderTpl', { static: true })
  targetIpHeaderTpl: TemplateRef<any>;
  @ViewChild('networkNameTpl', { static: true }) networkNameTpl: TemplateRef<
    any
  >;
  @ViewChild('preallocationTpl', { static: true })
  preallocationTpl: TemplateRef<any>;
  @ViewChild('thExtHelp', { static: true }) thExtHelp: TemplateRef<any>;
  @ViewChild('originalPreallocation', { static: true })
  originalPreallocation: TemplateRef<any>;
  @ViewChild('lvRadioTable', { static: false })
  lvRadioTable: DatatableComponent;

  constructor(
    private fb: FormBuilder,
    public i18n: I18NService,
    private appService: AppService,
    private dataMapService: DataMapService,
    private messageService: MessageService,
    private appUtilsService: AppUtilsService,
    private baseUtilService: BaseUtilService,
    private restoreV2Service: RestoreApiV2Service,
    private protectedResourceApiService: ProtectedResourceApiService
  ) {}

  ngOnDestroy(): void {
    this.destroy$.next(true);
    this.destroy$.complete();
  }

  ngOnInit(): void {
    this.isNutanix =
      this.rowCopy?.resource_type === DataMap.Resource_Type.nutanix.value;
    this.isHCI =
      this.rowCopy?.resource_type === DataMap.Resource_Type.HCI.value;

    this.networkHelpLabel = this.i18n.get(
      'protection_cnware_restore_network_help_label',
      [
        RESOURCE_CONFIG[this.rowCopy?.resource_type]?.tooltip ??
          ResourceType[this.rowCopy?.resource_type]
      ]
    );
    this.initConfig();
    this.initForm();
    defer(() => this.getOriginalVmDisk());
    this.initCopyVerifyDisableLabel();
    this.getProxyOptions();
    this.getOriginalTargetDisk();
    this.getOriginalNetworkCard();
    this.getOriginalPortGroupOptions();
    this.setSearchState();
  }
  getSubType() {
    if (this.isDiskRestore) {
      switch (this.rowCopy.resource_type) {
        case DataMap.Resource_Type.HCI.value:
          return [
            DataMap.Resource_Type.HCIHostPool.value,
            DataMap.Resource_Type.HCIHost.value,
            DataMap.Resource_Type.HCIVm.value
          ];
        default:
          return [];
      }
    } else {
      switch (this.rowCopy.resource_type) {
        case DataMap.Resource_Type.HCI.value:
          return [
            DataMap.Resource_Type.HCIHostPool.value,
            DataMap.Resource_Type.HCIHost.value
          ];
        default:
          return [];
      }
    }
  }
  // 由于搜索是输入框change触发，防止触发多次搜索。
  setSearchState() {
    this.searchTrigger$
      .pipe(
        switchMap(searchKey => {
          this.searchVmKey = searchKey;
          return this.protectedResourceApiService.ListResources({
            akLoading: false,
            pageNo: CommonConsts.PAGE_START,
            pageSize: CommonConsts.PAGE_SIZE_MAX,
            conditions: JSON.stringify({
              subType: this.getSubType(),
              name: [['~~'], searchKey]
            })
          });
        }),
        takeUntil(this.destroy$)
      )
      .subscribe(res => {
        // 响应结果回来时，搜索值已清空，则不更新树
        if (!this.currentSearchKey) {
          return;
        }
        each(res.records, item => {
          assign(item, {
            label: item.name,
            contentToggleIcon: this.getResourceIcon(item),
            children: this.getIsChildren(item),
            disabled: this.getIsDisabled(item),
            isLeaf: this.getIsLeaf(item),
            expanded: false
          });
        });
        this.serverTreeData = res.records;
      });
  }

  initCopyVerifyDisableLabel() {
    if (
      includes([this.CopyDataVerifyStatus.noGenerate.value], this.verifyStatus)
    ) {
      this.copyVerifyDisableLabel = this.i18n.get(
        'common_generate_verify_file_disable_label'
      );
    }
    if (
      includes([this.CopyDataVerifyStatus.Invalid.value], this.verifyStatus)
    ) {
      this.copyVerifyDisableLabel = this.i18n.get(
        'common_invalid_verify_file_disable_label'
      );
    }
  }

  getProxyOptions() {
    const extParams = {
      conditions: JSON.stringify({
        type: 'Plugin',
        subType: [`${this?.rowCopy?.resource_type}Plugin`]
      })
    };
    this.appUtilsService.getResourceByRecursion(
      extParams,
      params => this.protectedResourceApiService.ListResources(params),
      resource => {
        resource = resource.filter(
          item =>
            item.environment?.linkStatus ===
            DataMap.resource_LinkStatus_Special.normal.value
        );
        const hostArray = [];
        each(resource, item => {
          const tmp = item.environment;
          if (
            tmp.extendInfo.scenario === DataMap.proxyHostType.external.value
          ) {
            hostArray.push({
              ...tmp,
              key: tmp.uuid,
              value: tmp.uuid,
              label: `${tmp.name}(${tmp.endpoint})`,
              isLeaf: true
            });
          }
        });
        this.proxyOptions = hostArray;
      }
    );
  }

  initConfig() {
    console.log(this.rowCopy, 'this.rowCopy');
    this.isDiskRestore = this.rowCopy.diskRestore === true;

    const cols: TableCols[] = [
      {
        key: 'device_id',
        name: this.i18n.get('protection_fc_disk_name_label')
      },
      {
        key: 'adapter_type',
        name: this.i18n.get('common_bus_type_label'),
        cellRender: {
          type: 'status',
          config: this.dataMapService.toArray('cnwareDiskType')
        }
      },
      {
        key: 'size_gb',
        name: this.i18n.get('protection_fc_disk_capacity_label'),
        cellRender: this.sizeTpl
      }
    ];
    // 选择需要恢复的磁盘
    this.originDiskTableConfig = {
      table: {
        async: false,
        columns: [...cols],
        compareWith: 'device_id',
        colDisplayControl: false,
        rows: {
          selectionMode: 'multiple',
          selectionTrigger: 'selector',
          showSelector: true
        },
        selectionChange: selection => {
          const canceledDisk = differenceBy(
            this.recoveryDiskTableData?.data,
            selection,
            'device_id'
          );

          this.cacheSelectedDisk = reject(this.cacheSelectedDisk, item =>
            includes(map(canceledDisk, 'recoveryDisk'), item)
          );

          this.cacheSelectedDiskName = reject(
            this.cacheSelectedDiskName,
            item => includes(map(canceledDisk, 'targetDiskName'), item)
          );

          // 操作前以选中的的目标磁盘
          const oldTargetDiskNames = map(
            this.recoveryDiskTableData?.data,
            'device_id'
          );
          console.log(
            size(selection),
            size(this.recoveryDiskTableData?.data),
            selection,
            this.recoveryDiskTableData?.data,
            this.targetDiskNameOptions,
            this.cacheSelectedDiskName,
            'this.recoveryDiskTableData.data111'
          );
          this.recoveryDiskTableData = {
            data:
              size(selection) > size(this.recoveryDiskTableData?.data)
                ? selection.map(item => {
                    // 勾选新增磁盘
                    if (!oldTargetDiskNames.includes(item.device_id)) {
                      return {
                        ...item,
                        targetDiskName: undefined,
                        recoveryDiskType: this.EXIST_DISK
                      };
                    } else {
                      return item;
                    }
                  })
                : selection,
            total: size(selection)
          };

          each(this.recoveryDiskTableData.data, item => {
            assign(item, {
              recoveryDisk: this.isDencrypted
                ? item.device_id
                : item.recoveryDisk,
              diskOptions: isEmpty(this.targetDisksOptions)
                ? null
                : filter(this.targetDisksOptions, value => {
                    return this.filterDisk(value, item);
                  }),
              targetDiskNameOptions: filter(
                cloneDeep(this.targetDiskNameOptions),
                value => {
                  return this.filterDiskName(value, item);
                }
              )
            });
          });
          if (this.isDiskRestore) {
            this.setDiskDatastoreOptions();
          }
          this.disableOkBtn();

          console.log(
            this.recoveryDiskTableData.data,
            'this.recoveryDiskTableData.data222'
          );
        }
      },
      pagination: {
        mode: 'simple',
        showPageSizeOptions: false,
        winTablePagination: true,
        showTotal: true,
        pageSize: CommonConsts.PAGE_SIZE_SMALL
      }
    };
    // 虚拟机磁盘文件
    this.recoveryDiskTableConfig = {
      table: {
        async: false,
        columns: [
          ...cols,
          {
            key: 'recoveryType',
            width: 180,
            name: this.i18n.get('common_type_label'),
            hidden: !this.isDiskRestore,
            cellRender: this.recoveryTypeTpl
          },
          {
            key: 'recoveryDisk',
            width: this.isDiskRestore ? 460 : 360,
            name: this.isDiskRestore
              ? this.i18n.get('common_target_disk_label')
              : this.i18n.get('protection_tagert_database_label'),
            thExtra: this.thExtHelp,
            cellRender: this.targetDiskTpl
          }
        ],
        compareWith: 'device_id',
        colDisplayControl: false
      },
      pagination: {
        mode: 'simple',
        showPageSizeOptions: false,
        winTablePagination: true,
        showTotal: true,
        pageSize: CommonConsts.PAGE_SIZE_SMALL
      }
    };

    this.networkTableConfig = {
      table: {
        async: false,
        columns: [
          {
            key: 'name',
            name: this.i18n.get('protection_recovery_network_card_name_label'),
            cellRender: this.networkNameTpl
          },
          {
            key: 'port',
            name: this.i18n.get('protection_hci_network_device_label'),
            cellRender: this.portGroupTpl
          }
        ],
        compareWith: 'uuid',
        colDisplayControl: false
      },
      pagination: {
        mode: 'simple',
        showPageSizeOptions: false,
        winTablePagination: true,
        showTotal: true,
        pageSize: CommonConsts.PAGE_SIZE_SMALL
      }
    };
    if (this.restoreType === RestoreV2Type.InstanceRestore) {
      this.storageTableConfig = {
        table: {
          async: false,
          columns: [
            {
              key: 'storageSanName',
              name: this.i18n.get('protection_hci_storage_name_label'),
              cellRender: this.originalPreallocation
            },
            {
              key: 'storageType',
              name: this.i18n.get('protection_hci_storage_type_label'),
              cellRender: this.preallocationTpl
            }
          ],
          compareWith: 'uuid',
          colDisplayControl: false
        },
        pagination: {
          mode: 'simple',
          showPageSizeOptions: false,
          winTablePagination: true,
          showTotal: true,
          pageSize: CommonConsts.PAGE_SIZE_SMALL
        }
      };
    }
  }

  clearTargetDisk() {
    each(this.recoveryDiskTableData?.data, item => {
      item.recoveryDisk = '';
      item.targetDiskName = '';
      item.recoveryDatastore = '';
      assign(item, {
        diskOptions: [],
        targetDiskNameOptions: []
      });
    });

    this.targetDatastoreOptions = [];
    this.disableOkBtn();
  }

  clearTargetPortGroup() {
    each(this.networkTableData?.data, item => {
      item.recoveryPortGroup = '';
      item.targetIp = '';
      assign(item, {
        portGroupOptions: []
      });
    });
    this.targetPortGroupOptions = [];
    this.disableOkBtn();
  }

  // 磁盘恢复时，新位置的目标虚拟机的操作系统不能与原位置的目标虚拟机的操作系统不同
  validTargetServer(): ValidatorFn {
    return (control: AbstractControl): { [key: string]: any } | null => {
      // 获取副本中property中原位置的操作系统类型（内核名称 'linux' | 'windows'）
      const originOsType = this.properties?.extendInfo?.vm_conf.os_option?.kernel_name
        ?.toLowerCase()
        .charAt(0);

      // 获取最新选中的目标虚拟机
      const targetServer = control.value;
      if (targetServer?.length) {
        // 获取目标虚拟机的操作系统类型 'l2664'
        const firstServer = first(targetServer);

        const details = JSON.parse(
          (firstServer as any)?.extendInfo?.details || '{}'
        );
        const targetOsType = details?.osType?.toLowerCase().charAt(0);
        if (originOsType !== targetOsType) {
          return { osTypeErrorTip: { value: control.value } };
        }
      }
      return null;
    };
  }

  listenForm() {
    this.formGroup.get('restoreTo').valueChanges.subscribe(res => {
      if (this.isDiskRestore) {
        this.clearTargetDisk();
      }
      // 原位置
      if (res === RestoreV2LocationType.ORIGIN) {
        this.formGroup.get('targetServer').clearValidators();
        this.formGroup.get('targetRecoveryPool').clearValidators();
        if (this.isDiskRestore) {
          this.getOriginalTargetDisk();
        } else {
          this.getOriginalPortGroupOptions();
        }
        // 新位置
      } else {
        this.getEnvironment();
        this.formGroup
          .get('targetServer')
          .setValidators([this.baseUtilService.VALID.required()]);

        if (this.isDiskRestore) {
          this.formGroup
            .get('targetServer')
            .setValidators([
              this.baseUtilService.VALID.required(),
              this.validTargetServer()
            ]);
          defer(() =>
            this.getNewTargetDisk(first(this.formGroup.value.targetServer))
          );
        } else {
          this.formGroup
            .get('targetServer')
            .setValidators([this.baseUtilService.VALID.required()]);
          defer(() =>
            this.getPortGroupOptions(first(this.formGroup.value.targetServer))
          );
        }
      }
      this.formGroup.get('targetServer').updateValueAndValidity();
    });

    this.formGroup
      .get('isUseStoragePerformanceLabel')
      .valueChanges.subscribe(res => {
        if (res) {
          this.formGroup
            .get('storageTagId')
            .setValidators([this.baseUtilService.VALID.required()]);
        } else {
          this.formGroup.get('storageTagId').clearValidators();
        }
      });

    this.formGroup.get('targetServer').valueChanges.subscribe(res => {
      if (isEmpty(res)) {
        return;
      }
      defer(() => {
        if (this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN) {
          return;
        }
        const selectedRes = first(res);
        if (this.isDiskRestore) {
          this.getNewTargetDisk(selectedRes);
          if (isEmpty(this.rowCopyBootType)) {
            // rowCopyBootType为空时直接提示启动方式无法获取
            this.getBootOptionsTip(selectedRes);
          } else {
            this.getResourceDetail(selectedRes);
          }
        } else {
          // HCI 恢复返回的是scp资源池内所有的存储。通过hostPool进行过滤
          this.getDataStore(selectedRes);
          this.getPortGroupOptions(selectedRes);
        }
      });
    });
  }

  initForm() {
    this.resourceProperties = JSON.parse(
      this.rowCopy?.resource_properties || '{}'
    );
    this.originLocation = this.resourceProperties.path;
    this.restoreToNewLocationOnly =
      includes(
        [
          DataMap.CopyData_generatedType.replicate.value,
          DataMap.CopyData_generatedType.reverseReplication.value,
          DataMap.CopyData_generatedType.cascadedReplication.value
        ],
        this.rowCopy?.generated_by
      ) ||
      this.rowCopy.is_replicated ||
      this.rowCopy?.resource_status === DataMap.Resource_Status.notExist.value;
    const properties = JSON.parse(this.rowCopy.properties);
    this.properties = properties;
    this.rowCopyBootType =
      properties?.extendInfo?.vm_conf?.hardware_option?.bios.bios_type || null;
    this.verifyStatus = properties?.verifyStatus;
    // 加密的数据只能恢复到原位置, 已有磁盘
    if (this.isDiskRestore) {
      const isEncrypted =
        properties?.extendInfo?.vm_conf?.advanced_option?.encrypted;
      this.isDencrypted = isEncrypted;
      this.restoreToSameLocationOnly = isEncrypted;
      if (isEncrypted) {
        this.typeOptions = this.typeOptions.filter(item => {
          return item.value === this.EXIST_DISK;
        });
      }
    }

    this.formGroup = this.fb.group({
      restoreTo: new FormControl(RestoreV2LocationType.ORIGIN),
      vmName: new FormControl('', {
        validators: [
          this.baseUtilService.VALID.name(CommonConsts.REGEX.cnwareName, true),
          this.baseUtilService.VALID.maxLength(this.nameMaxLength)
        ]
      }),
      targetServer: new FormControl([]),
      targetPool: new FormControl(StorageLocation.Same),
      targetRecoveryPool: new FormControl(''),
      proxyHost: new FormControl([]),
      restoreAutoPowerOn: new FormControl(true),
      copyVerify: new FormControl(false),
      cleanOriginVM: new FormControl(false),
      openInterface: new FormControl(false),
      isUseStoragePerformanceLabel: new FormControl(true),
      storageTagId: new FormControl('')
    });

    if (this.isDiskRestore) {
      this.formGroup.get('vmName').clearValidators();
    }

    this.listenForm();

    this.formGroup.valueChanges.subscribe(() =>
      defer(() => this.disableOkBtn())
    );

    if (this.restoreToNewLocationOnly) {
      defer(() =>
        this.formGroup.get('restoreTo').setValue(RestoreV2LocationType.NEW)
      );
    }
  }

  getOriginalNetworkCard() {
    if (this.isDiskRestore) {
      return;
    }
    let properties;
    let networks;
    properties = JSON.parse(this.rowCopy?.properties || '{}');
    networks =
      properties?.extendInfo?.vm_conf?.hardware_option?.network_adapters || [];
    this.networkTableData = {
      data: networks || [],
      total: size(networks) || 0
    };
  }

  getOriginalPortGroupOptions() {
    if (this.restoreToNewLocationOnly || this.isDiskRestore) {
      return;
    }
    this.getPortGroupOptions({
      uuid: this.resourceProperties.parent_uuid,
      root_uuid: this.resourceProperties.root_uuid
    });
  }
  // 获取端口组
  getPortGroupOptions(targetServer) {
    if (this.isDiskRestore) {
      return;
    }
    if (isEmpty(targetServer)) {
      return;
    }
    this.appUtilsService
      .getResourcesDetails(targetServer, ResourceDetailType.portGroup)
      .subscribe(recordsTemp => {
        const children = reduce(
          recordsTemp,
          (acc, item) => {
            const details = JSON.parse(item?.extendInfo?.details || '{}');
            // 交换机
            if (details.dvswitchId) {
              acc.dvswitch.push(
                assign(item, {
                  label: details.dvswitchName,
                  isLeaf: true,
                  key: details.dvswitchId,
                  switchType: 'dvswitch'
                })
              );
              // 虚拟交换机
            } else {
              acc.bvswitch.push(
                assign(item, {
                  label: item?.name,
                  isLeaf: false,
                  disabled: true,
                  expanded: true,
                  switchType: 'bvswitch',
                  children: details.vlanGroup?.map(vlan => ({
                    ...vlan,
                    label: vlan.name,
                    isLeaf: true,
                    key: vlan.id
                  }))
                })
              );
            }
            return acc;
          },
          {
            // 虚拟交换机
            bvswitch: [],
            // 交换机
            dvswitch: []
          }
        );
        if (children.bvswitch?.length || children.dvswitch?.length) {
          // 虚拟交换机
          if (children.bvswitch?.length) {
            this.targetPortGroupOptions = [
              ...(children.bvswitch?.length
                ? [
                    {
                      label: this.i18n.get('protection_hci_bvs_switch_label'),
                      isLeaf: false,
                      disabled: true,
                      expanded: true,
                      children: children.bvswitch
                    }
                  ]
                : []),
              ...(children.dvswitch?.length
                ? [
                    {
                      label: this.i18n.get('protection_hci_dvs_switch_label'),
                      isLeaf: false,
                      disabled: true,
                      expanded: true,
                      children: children.dvswitch
                    }
                  ]
                : [])
            ];
          }
        } else {
          this.targetPortGroupOptions = [];
        }
        this.cachePortGroupOptions = [];
        this.setPortGroupOptions();
        this.disableOkBtn();
      });
  }
  // 查找树中符合条件的节点
  findNode(tree, predicate) {
    if (!Array.isArray(tree) || tree.length === 0) return null;

    for (const node of tree) {
      if (predicate(node)) return node;

      if (node?.children?.length) {
        const _data = node?.children?.map(v => {
          return {
            ...v,
            parent: node
          };
        });
        const found = this.findNode(_data, predicate);
        if (found) return found;
      }
    }

    return null;
  }
  getDefaultPortGroup(item): string | any[] {
    // hci原位置恢复，默认选中/回显原vlan
    if (this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN) {
      const data = this.findNode(this.targetPortGroupOptions, node => {
        // port_id : bvs 虚拟交换机 或 device_id : dvs 交换机 匹配
        return (
          (node?.id && node?.id === item?.port_id) ||
          node.key === item?.device_id
        );
      });
      // console.log(data, 'data');
      return data ? [data] : [];
    }
    return '';
  }

  setPortGroupOptions() {
    if (!isEmpty(this.networkTableData?.data)) {
      console.log(this.networkTableData?.data, 'this.networkTableData?.data');
      each(this.networkTableData?.data, item => {
        item.recoveryPortGroup = this.getDefaultPortGroup(item);
        item.targetIp = '';
        assign(item, {
          portGroupOptions: cloneDeep(this.targetPortGroupOptions)
        });
      });
    }
  }

  getOriginalVmDisk() {
    const properties = JSON.parse(this.rowCopy.properties);

    let needRestoreDisks =
      properties.extendInfo?.vm_conf.hardware_option.disks || [];
    // console.log(needRestoreDisks, 'needRestoreDisks');
    each(needRestoreDisks, item => {
      if (this.isDiskRestore) {
        assign(item, {
          diskOptions: [],
          targetDiskNameOptions: [],
          recoveryDiskType: this.EXIST_DISK
        });
      } else {
        assign(item, {
          datastoreOptions: []
        });
      }
    });
    if (this.isDiskRestore) {
      this.originDiskTableData = {
        data: needRestoreDisks,
        total: size(needRestoreDisks)
      };
    } else {
      this.recoveryDiskTableData = {
        data: needRestoreDisks,
        total: size(needRestoreDisks)
      };
    }
  }

  getOriginalTargetDisk(isOriginal = true) {
    if (this.restoreToNewLocationOnly) {
      return;
    }
    if (this.isDiskRestore) {
      this.getTargetDisk(this.resourceProperties);
    }
    this.getDataStore(
      {
        uuid: this.resourceProperties.parent_uuid,
        root_uuid: this.resourceProperties.root_uuid
      },
      isOriginal
    );
  }

  getNewTargetDisk(targetServer) {
    if (!targetServer) {
      return;
    }
    this.getTargetDisk(targetServer);
    this.getDataStore({
      uuid: targetServer.parentUuid,
      root_uuid: targetServer.rootUuid
    });
  }

  getEnvironment(recordsTemp?: any[], startPage?: number) {
    if (!isEmpty(this.serverTreeData)) {
      return;
    }
    this.protectedResourceApiService
      .ListResources({
        queryDependency: true,
        pageNo: startPage || CommonConsts.PAGE_START,
        pageSize: CommonConsts.PAGE_SIZE_MAX,
        conditions: JSON.stringify({
          subType: this?.rowCopy?.resource_type,
          type: this?.rowCopy?.resource_type
        })
      })
      .subscribe((res: any) => {
        const agentId = get(
          res.records[0]?.dependencies?.agents[0],
          'uuid',
          null
        );
        if (!recordsTemp) {
          recordsTemp = [];
        }
        if (!isNumber(startPage)) {
          startPage = CommonConsts.PAGE_START;
        }
        startPage++;
        recordsTemp = [...recordsTemp, ...res.records];
        if (
          startPage ===
            Math.ceil(res.totalCount / CommonConsts.PAGE_SIZE_MAX) ||
          res.totalCount === CommonConsts.PAGE_START
        ) {
          this.serverTreeData = map(recordsTemp, item => {
            return {
              ...item,
              agentId,
              label: item.name,
              disabled: true,
              contentToggleIcon: this.getResourceIcon(item),
              children: [],
              isLeaf: false,
              expanded: false
            };
          });
          // 保存数据，用于搜索复原
          this.originalTreeData = cloneDeep(this.serverTreeData);
          return;
        }
        this.getEnvironment(recordsTemp, startPage);
      });
  }

  filterDisk(value, item) {
    // item recoveryDiskTableData.data 原始磁盘  device_id
    // value targetDisksOptions 目标磁盘 name/label
    // 获取原始磁盘是否为系统盘
    const properties = JSON.parse(this.rowCopy.properties);
    const bios = properties.extendInfo?.vm_conf.hardware_option.bios || {};

    // 获取目标磁盘是否是系统盘
    const details = JSON.parse(value?.extendInfo?.details || '{}');
    // 加密的数据只能恢复到原磁盘,
    if (this.isDencrypted) {
      return value.label === item.device_id;
    }
    // 系统盘可以恢复到数据盘和系统盘
    // 数据盘不能恢复到系统盘
    if (bios.boot_disk !== item.device_id) {
      return (
        !includes(this.cacheSelectedDisk, value.label) &&
        details.bootOrder !== '1' &&
        +value.size >= +item.size_gb * 1024 * 1024 * 1024
      );
    }

    return (
      !includes(this.cacheSelectedDisk, value.label) &&
      +value.size >= +item.size_gb * 1024 * 1024 * 1024
    );
  }
  // 批量获取目标磁盘
  batchRecoveryDiskTable(recordsTemp) {
    each(recordsTemp, item => {
      assign(item, JSON.parse(item.extendInfo?.details));
    });
    console.log(recordsTemp, 'recordsTemp');
    this.targetDisksOptions = map(recordsTemp, item => {
      return assign(item, {
        label: item.name,
        isLeaf: true
      });
    });
    // 过滤磁盘名称
    this.getOriginalDiskName();

    this.cacheSelectedDisk = [];

    if (!isEmpty(this.recoveryDiskTableData?.data)) {
      let index = 0;

      // 清空选中
      each(this.recoveryDiskTableData?.data, item => {
        item.recoveryDisk = '';
        item.targetDiskName = '';
      });

      // 设置新建磁盘时，默认为第一个可选的磁盘名称
      each(this.recoveryDiskTableData?.data, item => {
        if (item.recoveryDiskType === this.NEW_DISK) {
          assign(item, {
            targetDiskName: this.targetDiskNameOptions[index].label
          });
          index++;
        }
      });

      // 设置已缓存新建磁盘
      this.cacheSelectedDiskName = reject(
        map(this.recoveryDiskTableData?.data, 'targetDiskName'),
        item => isEmpty(item)
      );

      // 设置已有磁盘和新建磁盘的下拉数据
      each(this.recoveryDiskTableData?.data, item => {
        assign(item, {
          diskOptions: filter(cloneDeep(this.targetDisksOptions), val => {
            return this.filterDisk(val, item);
          }),
          targetDiskNameOptions: filter(
            cloneDeep(this.targetDiskNameOptions),
            val => {
              return this.filterDiskName(val, item);
            }
          )
        });
      });
    }
  }

  getTargetDisk(targetServer) {
    if (isEmpty(targetServer)) {
      return;
    }
    this.appUtilsService
      .getResourcesDetails(
        targetServer,
        DISK_TYPE_CONFIG[this.rowCopy?.resource_type]
      )
      .subscribe(recordsTemp => {
        console.log(recordsTemp, 'disk resource');
        this.batchRecoveryDiskTable(recordsTemp);
        this.disableOkBtn();
      });
  }
  // 将其他已经选中的磁盘过滤掉
  filterDiskName(value, item) {
    return (
      !includes(this.cacheSelectedDiskName, value.label) ||
      value.label === item.targetDiskName
    );
  }
  // 过滤可用的磁盘名称
  getOriginalDiskName() {
    console.log(this.targetDisksOptions, 'targetDisksOptions');
    this.targetDiskNameOptions = filter(
      this.originTargetDiskNameOptions,
      ({ value }) => {
        const properties = JSON.parse(this.rowCopy.properties);
        // 目前取的是副本上的cdrom。文档上写的是固定 ide2
        const cdroms =
          properties.extendInfo?.vm_conf.hardware_option.cdroms || [];
        // 过滤 cdroms中的磁盘; 过滤虚拟机中已使用的磁盘;
        let bool = true;
        if (this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN) {
          bool = !includes(
            this.targetDisksOptions.map(item => item.name),
            value
          );
        } else {
          bool = !includes(
            this.targetDisksOptions.map(item => item.name),
            value
          );
        }
        return (
          !includes(
            cdroms.map(item => item.id),
            value
          ) && bool
        );
      }
    );

    console.log(this.targetDiskNameOptions, '11this.targetDiskNameOptions');
  }
  // 过滤hostPool下的存储和存储性能标签
  filterDataStore(selectedRes) {
    console.log(selectedRes, this.originalDatastoreOptions, 'selectedRes');
    // 获取存储
    const storageOptions = this.originalDatastoreOptions
      .filter(value => {
        const details = JSON.parse(value.extendInfo?.details || '{}');
        //  判断是否可用 && 不是nfs
        const isAvailable =
          details.status === 1 && details.storageType !== 'nfs';
        if (!isAvailable) return false;
        if (selectedRes?.subType === DataMap.Resource_Type.HCIHostPool.value) {
          return value.parentUuid === selectedRes.uuid;
        }
        return value.parentUuid === selectedRes.parentUuid;
      })
      .map(value => {
        const details = JSON.parse(value.extendInfo?.details || '{}');
        return {
          ...value,
          details: details
        };
      });
    const storageTagOptions = chain(storageOptions)
      .map(value => {
        const details = value.details;
        return {
          label: details.storagesTagName,
          value: details.storageTagId,
          isLeaf: true
        };
      })
      .filter(value => value.value)
      .uniqBy('value')
      .value();
    console.log(storageOptions, 'storageOptions');

    this.storageTagOptions = storageTagOptions;
    this.storageOptions = storageOptions;
  }
  // 获取数据存储
  getDataStore(targetHost, isOriginal = false) {
    if (isEmpty(targetHost)) {
      return;
    }
    this.appUtilsService
      .getResourcesDetails(targetHost, ResourceDetailType.storagePool)
      .subscribe(recordsTemp => {
        const datastores = map(recordsTemp, item => {
          const details = JSON.parse(item.extendInfo?.details || '{}');
          return assign(item, {
            capacity: details?.available || 0,
            showCapacity: details?.available || 0,
            label: item.name,
            value: details.storageSanId,
            isLeaf: true
          });
        });
        console.log(datastores, 'datastores');
        if (isOriginal && !this.isDiskRestore) {
          this.originalDatastoreOptions = datastores;
          return;
        }
        this.targetDatastoreOptions = datastores;
        this.cacheSelectedDatastore = [];

        // 设置存储性能标签/存储选择
        this.filterDataStore(targetHost);

        // 清空已选中的存储性能标签/存储选择
        this.formGroup.get('storageTagId').setValue(undefined);
        this.lvRadioTable?.deleteSelection([]);

        // 磁盘恢复清空存储
        if (!isEmpty(this.recoveryDiskTableData?.data)) {
          each(this.recoveryDiskTableData?.data, item => {
            item.recoveryDatastore = '';
          });
          this.setDiskDatastoreOptions();
        }
        this.disableOkBtn();
      });
  }

  getResourceIcon(node) {
    switch (node.subType) {
      case ResourceType.HCI:
        return node.linkStatus ===
          DataMap.resource_LinkStatus_Special.normal.value
          ? 'aui-icon-vCenter'
          : 'aui-icon-vCenter-offine';
      case DataMap.Resource_Type.HCIHostPool.value:
        return 'aui-icon-host-pool';
      case DataMap.Resource_Type.HCIHost.value:
        return 'aui-icon-host';
      default:
        return 'aui-sla-vm';
    }
  }

  expandedChange(event) {
    if (!event.expanded || event.children?.length) {
      return;
    }
    event.children = [];
    this.getExpandedChangeData(event);
  }

  getExpandedChangeData(event) {
    const extParams = {
      conditions: JSON.stringify({
        parentUuid: event.uuid
      })
    };
    this.appUtilsService.getResourceByRecursion(
      extParams,
      params => this.protectedResourceApiService.ListResources(params),
      resource => {
        each(resource, item => {
          assign(item, {
            label: item.name,
            disabled: this.getIsDisabled(item),
            contentToggleIcon: this.getResourceIcon(item),
            children: this.getIsChildren(item),
            isLeaf: this.getIsLeaf(item),
            expanded: false
          });
          if (event?.agentId) {
            // 往下传递客户端ID
            set(item, 'agentId', event.agentId);
          }
          event.children.push(item);
        });
        this.serverTreeData = [...this.serverTreeData];
        // 保存数据，用于搜索复原
        if (!this.currentSearchKey) {
          this.originalTreeData = cloneDeep(this.serverTreeData);
        }
      }
    );
  }
  // 获取是否禁用
  getIsDisabled(item) {
    if (this.isDiskRestore) {
      return !includes([DataMap.Resource_Type.HCIVm.value], item.subType);
    }
    return !includes([DataMap.Resource_Type.HCIHost.value], item.subType);
  }
  // 获取子节点
  getIsChildren(item) {
    if (
      this.isDiskRestore &&
      includes([DataMap.Resource_Type.HCIVm.value], item.subType)
    ) {
      return null;
    }
    if (includes([DataMap.Resource_Type.HCIHost.value], item.subType)) {
      return null;
    }
    return [];
  }
  // 获取是否是叶子节点
  getIsLeaf(item) {
    if (this.isDiskRestore) {
      return includes([DataMap.Resource_Type.HCIVm.value], item.subType);
    } else {
      return includes([DataMap.Resource_Type.HCIHost.value], item.subType);
    }
  }

  // 获取端口组名称
  getPortGroupName(recoveryPortItem) {
    if (!recoveryPortItem) {
      return '';
    }
    const firstParent = recoveryPortItem?.parent?.parent?.label;
    return `${firstParent ? firstParent + '/' : ''}${
      recoveryPortItem?.parent?.label
    }/${recoveryPortItem?.label}`;
  }

  disableOkBtn() {
    const validStorage = this.formGroup.value.isUseStoragePerformanceLabel
      ? !!this.formGroup.value.storageTagId
      : this.lvRadioTable?.getRenderSelection()[0]?.details?.storageSanId;

    if (this.isDiskRestore) {
      this.valid$.next(
        this.formGroup.valid &&
          !isEmpty(this.recoveryDiskTableData?.data) &&
          every(this.recoveryDiskTableData?.data, item => {
            return item.recoveryDiskType === this.NEW_DISK
              ? !isEmpty(item.targetDiskName)
              : !isEmpty(item.recoveryDisk);
          })
      );
    } else {
      const validPortGroup =
        !isEmpty(this.networkTableData?.data) &&
        every(
          this.networkTableData?.data,
          item => !isEmpty(item.recoveryPortGroup)
        );

      if (this.restoreType === RestoreV2Type.InstanceRestore) {
        this.valid$.next(
          this.formGroup.value.restoreTo === RestoreV2LocationType.NEW
            ? this.formGroup.valid && validStorage && validPortGroup
            : this.formGroup.valid && validPortGroup
        );
      } else {
        this.valid$.next(
          this.formGroup.value.restoreTo === RestoreV2LocationType.NEW
            ? this.formGroup.valid && validPortGroup && validStorage
            : this.formGroup.valid && validPortGroup
        );
      }
    }
  }

  // 设置磁盘数据存储选项
  setDiskDatastoreOptions() {
    console.log(
      this.targetDatastoreOptions,
      this.recoveryDiskTableData?.data,
      '1111'
    );
    if (this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN) {
      // 原位置存储信息设置
      const details = JSON.parse(this.resourceProperties?.extendInfo?.details);
      const storageId = details?.diskList?.[0]?.storage_id;
      const storage = find(this.targetDatastoreOptions, { value: storageId });
      each(this.recoveryDiskTableData?.data, item => {
        assign(item, {
          recoveryDatastore: storage ? storage : ''
        });
      });
    } else {
      // 新位置存储信息设置
      const _targetServer = this.formGroup.value?.targetServer?.[0] || {};
      const details = JSON.parse(_targetServer.extendInfo?.details);
      const storageId = details?.diskList?.[0]?.storage_id;
      const storage = find(this.targetDatastoreOptions, { value: storageId });
      each(this.recoveryDiskTableData?.data, item => {
        assign(item, {
          recoveryDatastore: storage ? storage : ''
        });
      });
    }
  }

  // // 剩余数据存储容量计算
  // datastoreChange(item?) {
  //   this.cacheSelectedDatastore = reject(
  //     map(this.recoveryDiskTableData?.data, 'recoveryDatastore'),
  //     item => isEmpty(item)
  //   );
  //   each(this.targetDatastoreOptions, item => {
  //     if (includes(this.cacheSelectedDatastore, item.uuid)) {
  //       let usedCapacity = 0;
  //       each(this.recoveryDiskTableData?.data, v => {
  //         if (v.recoveryDatastore === item.uuid) {
  //           usedCapacity += v.volSizeInBytes;
  //         }
  //       });
  //       assign(item, {
  //         showCapacity: item.capacity - usedCapacity
  //       });
  //     } else {
  //       assign(item, {
  //         showCapacity: item.capacity
  //       });
  //     }
  //   });
  //   // 即时恢复存储池处理，切换存储池清空置备类型，需要重新选择
  //   if (item && this.restoreType === this.restoreV2Type.InstanceRestore) {
  //     assign(item, {
  //       recoveryPreallocation: ''
  //     });
  //   }
  //   this.setDiskDatastoreOptions();
  //   this.disableOkBtn();
  // }

  diskTypeChange(type, disk) {
    // 切换到新建磁盘
    if (type === this.NEW_DISK) {
      // 设置新磁盘时，默认为第一个可选的磁盘名称
      each(this.recoveryDiskTableData?.data, item => {
        if (!item.targetDiskName && item?.targetDiskNameOptions?.length) {
          const backDisk = item.targetDiskNameOptions[0]?.label;
          if (item.device_id === disk.device_id) {
            item.targetDiskName = backDisk;
          }
        }
      });
      // 切换到已有磁盘
    } else {
      each(this.recoveryDiskTableData?.data, item => {
        // 释放已选择的磁盘名称
        if (item.device_id === disk.device_id) {
          item.targetDiskName = '';
        }
      });
    }

    this.cacheSelectedDiskName = reject(
      map(this.recoveryDiskTableData?.data, 'targetDiskName'),
      item => isEmpty(item)
    );

    each(this.recoveryDiskTableData?.data, item => {
      item.targetDiskNameOptions = filter(
        cloneDeep(this.targetDiskNameOptions),
        value => {
          return this.filterDiskName(value, item);
        }
      );
    });
    this.disableOkBtn();
  }

  validDiskName(name, disk) {
    if (!name) {
      assign(disk, {
        nameInvalid: true,
        nameErrorTip: this.i18n.get('common_required_label')
      });
      return;
    }
    const diskNameReg = /^[a-zA-Z0-9_]{1}[a-zA-Z_0-9-.]*$/;
    const numberOnlyReg = /^[0-9]*$/;
    if (!diskNameReg.test(name) || numberOnlyReg.test(name)) {
      assign(disk, {
        nameInvalid: true,
        nameErrorTip: this.i18n.get('protection_cnware_new_disk_name_label')
      });
      return;
    }
    if (name.length > 80) {
      assign(disk, {
        nameInvalid: true,
        nameErrorTip: this.i18n.get('common_valid_maxlength_label', [80])
      });
      return;
    }
    delete disk.nameInvalid;
    delete disk.nameErrorTip;
  }

  diskNameChange(name, disk) {
    this.validDiskName(name, disk);
    this.disableOkBtn();
  }
  targetDiskNameChange(_, disk) {
    this.cacheSelectedDiskName = reject(
      map(this.recoveryDiskTableData?.data, 'targetDiskName'),
      item => isEmpty(item)
    );

    console.log(
      this.recoveryDiskTableData?.data,
      disk,
      this.cacheSelectedDiskName,
      'this.recoveryDiskTableData?.data'
    );
    each(this.recoveryDiskTableData?.data, item => {
      if (item.device_id === disk.device_id) {
        return;
      }
      item.targetDiskNameOptions = filter(
        this.targetDiskNameOptions,
        value =>
          value.label === item.targetDiskName ||
          this.filterDiskName(value, item)
      );
    });
    this.disableOkBtn();
  }
  diskChange(_, disk) {
    this.cacheSelectedDisk = reject(
      map(this.recoveryDiskTableData?.data, 'recoveryDisk'),
      item => isEmpty(item)
    );
    console.log(
      this.recoveryDiskTableData?.data,
      this.targetDisksOptions,
      disk,
      '2this.recoveryDiskTableData?.data'
    );
    each(this.recoveryDiskTableData?.data, item => {
      if (item.device_id === disk.device_id) {
        return;
      }
      item.diskOptions = filter(this.targetDisksOptions, value => {
        return (
          value.label === item.recoveryDisk || this.filterDisk(value, item)
        );
      });
    });
    this.disableOkBtn();
  }

  portGroupChange() {
    this.disableOkBtn();
  }

  preallocationChange() {
    this.disableOkBtn();
  }

  // 检查原位置恢复datastore容量
  checkOriginalDatastore(): boolean {
    const datastoreMap = {};
    each(this.recoveryDiskTableData?.data, item => {
      const datastore = find(
        this.originalDatastoreOptions,
        v => v.uuid === item.datastore?.poolId
      );
      if (datastore) {
        if (!datastoreMap[item.datastore?.poolId]) {
          datastoreMap[item.datastore?.poolId] = {
            total: datastore.capacity,
            used: item.volSizeInBytes
          };
        } else {
          datastoreMap[item.datastore?.poolId]['used'] =
            datastoreMap[item.datastore?.poolId]['used'] + item.volSizeInBytes;
        }
      }
    });
    if (isEmpty(datastoreMap)) {
      return true;
    }
    return every(values(datastoreMap), (item: any) => item.total >= item.used);
  }

  // 即时恢复检查目标端置备类型
  getPreallocationOptions(item) {
    let datastore;
    if (this.formGroup.value.targetPool === this.storageLocation.Same) {
      datastore = find(this.targetDatastoreOptions, {
        value: this.formGroup.value.targetRecoveryPool
      });
    } else {
      datastore = find(this.targetDatastoreOptions, {
        value: item.recoveryDatastore
      });
    }
    if (datastore) {
      const details = JSON.parse(datastore.extendInfo?.details || '{}');
      return Number(details.type) === this.NFS_STORAGE_TYPE
        ? this.offPreallocationOptions
        : this.preallocationOptions;
    }
    return [];
  }

  getTargetPath() {
    return this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN
      ? this.resourceProperties?.path
      : this.formGroup.value.targetServer[0]?.path;
  }

  getSubObjects() {
    if (this.isDiskRestore) {
      console.log(
        this.recoveryDiskTableData?.data,
        this.targetDisksOptions,
        'this.recoveryDiskTableData?.data'
      );
      return map(this.recoveryDiskTableData?.data, item => {
        let targetVolume;
        let sourceVolume;
        sourceVolume = {
          name: item.device_id,
          uuid: '',
          size_mb: item.size_gb * 1024
        };
        if (item.recoveryDiskType === this.EXIST_DISK) {
          targetVolume = {
            ...pick(
              find(this.targetDisksOptions, {
                label: item.recoveryDisk
              }),
              ['name']
            ),
            datastore: '',
            isNewDisk: 'false'
          };
        } else {
          console.log(
            this.targetDatastoreOptions,
            'this.targetDatastoreOptions'
          );
          targetVolume = {
            name: item.targetDiskName,
            uuid: '',
            datastore: item.recoveryDatastore,
            isNewDisk: 'true'
          };
        }
        console.log(sourceVolume, targetVolume, 'sourceVolume');
        return JSON.stringify({
          uuid: item.device_id,
          name: item.name,
          extendInfo: {
            targetVolume: JSON.stringify(targetVolume),
            sourceVolume: JSON.stringify(sourceVolume)
          }
        });
      });
    } else if (this.restoreType === RestoreV2Type.InstanceRestore) {
      const sameDatastore = find(this.targetDatastoreOptions, {
        value: this.formGroup.value.targetRecoveryPool
      });
      return map(this.recoveryDiskTableData?.data, item => {
        const newDatastore =
          this.formGroup.value.targetPool === StorageLocation.Same
            ? sameDatastore
            : find(this.targetDatastoreOptions, {
                value: item.recoveryDatastore
              });
        const targetDatastore =
          this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN
            ? item.datastore
            : {
                name: newDatastore?.name,
                poolId: newDatastore?.uuid,
                details: newDatastore?.extendInfo?.details
              };
        return JSON.stringify({
          uuid: item.uuid,
          name: item.name,
          extendInfo: {
            targetVolume: JSON.stringify({
              datastore: targetDatastore,
              preallocation: item.recoveryPreallocation
            })
          }
        });
      });
    } else {
      return map(this.recoveryDiskTableData?.data, item => {
        const newDatastore = find(this.targetDatastoreOptions, {
          value: item.recoveryDatastore
        });
        const targetDatastore =
          this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN
            ? item.datastore
            : {
                name: newDatastore?.name,
                poolId: newDatastore?.uuid,
                details: newDatastore?.extendInfo?.details
              };
        const tmpVolume = {
          datastore: targetDatastore
        };

        return JSON.stringify({
          uuid: item.uuid,
          name: item.name,
          extendInfo: {
            targetVolume: JSON.stringify(tmpVolume)
          }
        });
      });
    }
  }

  getTargetObject() {
    if (this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN) {
      if (this.restoreType === RestoreV2Type.InstanceRestore) {
        return this.resourceProperties.parent_uuid;
      }
      return this.resourceProperties.uuid;
    }
    return this.formGroup.value.targetServer[0]?.uuid;
  }

  getRestoreLocation(): string {
    if (this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN) {
      if (this.isDiskRestore) {
        return this.resourceProperties.path;
      } else {
        const paths = this.resourceProperties.path?.split('/');
        paths.pop();
        return paths.join('/');
      }
    } else {
      return this.formGroup.value.targetServer[0]?.path;
    }
  }

  getRestoreLevel(): string {
    // 普通恢复不加锁
    // 即时恢复开启覆盖原机后加锁
    // 磁盘恢复加锁
    return this.isDiskRestore
      ? '1'
      : this.restoreType === RestoreV2Type.InstanceRestore
      ? '2'
      : '0';
  }

  // 虚拟机搜索
  filterChange(value) {
    this.currentSearchKey = value;
    if (value === this.searchVmKey) {
      return;
    }
    if (!trim(value)) {
      this.serverTreeData = cloneDeep(this.originalTreeData);
      return;
    }
    this.searchTrigger$.next(trim(value));
  }

  getResourceDetail(data) {
    // 如果顶层传递了客户端ID，无需再次查询
    if (data?.agentId) {
      this.queryVMInfoById(data.agentId, data);
      return;
    }
    this.protectedResourceApiService
      .ListResources({
        pageNo: CommonConsts.PAGE_START,
        pageSize: CommonConsts.PAGE_SIZE,
        queryDependency: true,
        conditions: JSON.stringify({
          uuid: this.resourceProperties?.root_uuid
        })
      })
      .subscribe((res: any) => {
        if (first(res.records)) {
          const onlineAgents = res.records[0]?.dependencies?.agents;
          const agentId = onlineAgents[0].uuid;
          this.queryVMInfoById(agentId, data);
        }
      });
  }

  queryVMInfoById(agentId, vm) {
    const params = {
      agentId: agentId,
      envId: vm.rootUuid, // 顶层CNWareID
      resourceIds: [vm.parentUuid], // CNWare主机ID
      pageNo: CommonConsts.PAGE_START_EXTRA,
      pageSize: CommonConsts.PAGE_SIZE_MAX,
      conditions: JSON.stringify({
        resourceType: DataMap.Resource_Type.HCIVm.value,
        uuid: vm.uuid // 虚拟机ID
      })
    };

    this.appService.ListResourcesDetails(params).subscribe(res => {
      this.getBootOptionsTip(res.records);
    });
  }

  getBootOptionsTip(rowData?) {
    const event = isArray(rowData) ? first(rowData) : rowData;
    if (event?.subType === DataMap.Resource_Type.HCIVm.value) {
      const details = JSON.parse(get(event, 'extendInfo.details', '{}'));
      getBootTypeWarnTipByType(this, details?.bootType, this.rowCopyBootType);
    } else {
      this.bootOptionsWarnTip = '';
    }
  }

  getParams() {
    console.log(this.formGroup.value, 'this.formGroup.value');
    const _targetServer = this.formGroup.value?.targetServer?.[0] || {};
    // 原位置的时候， 获取副本中的资源池ID和主机ID
    // let azId;
    // let hostId;
    // if(this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN){

    // }else{
    //   azId = _targetServer.subType === DataMap.Resource_Type.HCIHostPool.value
    //           ? _targetServer.uuid
    //           : _targetServer.parentUuid
    //   hostId = _targetServer.subType === DataMap.Resource_Type.HCIHostPool.value
    //           ? null
    //           : _targetServer.uuid
    // }

    console.log(this.restoreType);
    const params = {
      copyId: this.rowCopy.uuid,
      agents: this.formGroup.value.proxyHost,
      targetEnv:
        this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN
          ? this.resourceProperties?.environment_uuid
          : this.formGroup.value.targetServer[0]?.rootUuid,
      //
      restoreType: this.isDiskRestore
        ? RestoreV2Type.FileRestore
        : this.restoreType,
      targetLocation: this.formGroup.value.restoreTo,
      subObjects: this.getSubObjects(),
      targetObject: this.getTargetObject(),
      extendInfo: {
        restoreLevel: this.getRestoreLevel(),
        // 只处理即时恢复
        actualRestoreType: this.isDiskRestore
          ? RestoreV2Type.FileRestore
          : this.restoreType,
        powerState: this.formGroup.value.restoreAutoPowerOn ? '1' : '0',
        copyVerify: this.formGroup.value.copyVerify ? 'true' : 'false',
        restoreLocation: this.getRestoreLocation(),
        storageDetail: JSON.stringify({
          azId:
            _targetServer.subType === DataMap.Resource_Type.HCIHostPool.value
              ? _targetServer.uuid
              : _targetServer.parentUuid,
          hostId:
            _targetServer.subType === DataMap.Resource_Type.HCIHostPool.value
              ? null
              : _targetServer.uuid,
          storageId:
            !this.formGroup.value.isUseStoragePerformanceLabel &&
            this.lvRadioTable.getRenderSelection()[0]?.details?.storageSanId
              ? this.lvRadioTable.getRenderSelection()[0]?.details?.storageSanId
              : null,
          storageTagId:
            this.formGroup.value.isUseStoragePerformanceLabel &&
            this.formGroup.value.storageTagId
              ? this.formGroup.value.storageTagId
              : null
        }),
        resourceLockId: this.rowCopy.resource_id
      }
    };

    // console.log(
    //   this.networkTableData?.data,
    //   this.targetPortGroupOptions,
    //   'this.networkTableData?.data'
    // );
    let detailInfo = map(this.networkTableData?.data, item => {
      const targetPortGroup = item.recoveryPortGroup[0];
      let details = {};
      if (targetPortGroup?.parent?.switchType === 'bvswitch') {
        details = JSON.parse(
          targetPortGroup.parent.extendInfo?.details || '{}'
        );
        assign(details, { portId: targetPortGroup.id, vif_id: item.vif_id });
      } else {
        details = JSON.parse(
          targetPortGroup.extendInfo?.details || '{}'
        );
        assign(details, { dvswitchId: targetPortGroup.key, vif_id: item.vif_id });
      }

      return {
        bridge: omit(item, ['parent', 'portGroupOptions', 'recoveryPortGroup']),
        portGroup: details
      };
    });
    console.log(detailInfo, 'detailInfo')

    if (!this.isDiskRestore) {
      assign(params.extendInfo, {
        vmName: this.formGroup.value.vmName,
        bridgeInterface: JSON.stringify({
          detail: detailInfo
        })
      });
      // 及时恢复原位置删除原机
      if (
        this.restoreType === RestoreV2Type.InstanceRestore &&
        this.formGroup.value.restoreTo === this.restoreLocationType.ORIGIN
      ) {
        assign(params.extendInfo, {
          cleanOriginVM: this.formGroup.value.cleanOriginVM ? '1' : '0'
        });
      }
      assign(params.extendInfo, {
        openInterface: this.formGroup.value.openInterface ? 'true' : 'false'
      });
    }
    if (this.rowCopy.status === DataMap.copydata_validStatus.invalid.value) {
      assign(params.extendInfo, {
        force_recovery: true
      });
    }

    return params;
  }
  radioSelect(item, event) {
    event.stopPropagation();
    this.lvRadioTable.toggleSelection(item);
    this.disableOkBtn();
  }

  restore(): Observable<void> {
    return new Observable<void>((observer: Observer<void>) => {
      const params = this.getParams();

      console.log(params, 'params');
      if (
        this.formGroup.value.restoreTo === RestoreV2LocationType.ORIGIN &&
        !this.checkOriginalDatastore()
      ) {
        this.messageService.error(
          this.i18n.get('protection_original_capacity_insufficient_label'),
          {
            lvMessageKey: 'error_key_cnware',
            lvShowCloseButton: true
          }
        );
        observer.error(null);
        observer.complete();
        return;
      }
      this.restoreV2Service
        .CreateRestoreTask({ CreateRestoreTaskRequestBody: params })
        .subscribe({
          next: () => {
            observer.next();
            observer.complete();
          },
          error: err => {
            observer.error(err);
            observer.complete();
          }
        });
    });
  }
}
