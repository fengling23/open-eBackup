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
import { Component, OnInit } from '@angular/core';
import {
  AbstractControl,
  FormBuilder,
  FormControl,
  FormGroup,
  ValidatorFn
} from '@angular/forms';
import {
  BackupCopyWhitelistManagementService,
  BaseUtilService,
  CommonConsts,
  DataMap,
  DataMapService,
  I18NService
} from 'app/shared';
import { includes, isEmpty, isUndefined, size, split, trim } from 'lodash';
import { Observable, Observer } from 'rxjs';

@Component({
  selector: 'aui-data-backup-create-white-list',
  templateUrl: './create-white-list.component.html',
  styleUrls: ['./create-white-list.component.less']
})
export class CreateWhiteListComponent implements OnInit {
  rowData;
  formGroup: FormGroup;
  dataMap = DataMap;
  typeOptions = this.dataMapService
    .toArray('dataBackupWhitelistType')
    .filter(item => {
      return (item.isLeaf = true);
    });

  errorTip = {
    ...this.baseUtilService.requiredErrorTip,
    pathError: this.i18n.get('common_path_error_label'),
    samePathError: this.i18n.get('protection_same_path_error_label'),
    unsupportPathError: this.i18n.get(
      'protection_unsupport_fileset_linux_path_label'
    ),
    invalidExtension: this.i18n.get(
      'explore_whitelist_file_extension_valid_label'
    )
  };

  constructor(
    private fb: FormBuilder,
    private i18n: I18NService,
    public dataMapService: DataMapService,
    private baseUtilService: BaseUtilService,
    private backupCopyWhitelistService: BackupCopyWhitelistManagementService
  ) {}

  ngOnInit(): void {
    this.initForm();
  }

  initForm() {
    this.formGroup = this.fb.group({
      type: new FormControl(DataMap.dataBackupWhitelistType.dir.value),
      name: new FormControl('', {
        validators: [this.baseUtilService.VALID.required(), this.validPath()]
      })
    });
    this.formGroup.get('type').valueChanges.subscribe(res => {
      if (res === DataMap.dataBackupWhitelistType.dir.value) {
        this.formGroup
          .get('name')
          .setValidators([
            this.baseUtilService.VALID.required(),
            this.validPath()
          ]);
      } else if (res === DataMap.dataBackupWhitelistType.file.value) {
        this.formGroup
          .get('name')
          .setValidators([
            this.baseUtilService.VALID.required(),
            this.validExtension()
          ]);
      } else {
        this.formGroup
          .get('name')
          .setValidators([this.baseUtilService.VALID.required()]);
      }
      this.formGroup.get('name').updateValueAndValidity();
    });
  }

  validExtension(): ValidatorFn {
    return (control: AbstractControl): { [key: string]: any } | null => {
      if (isUndefined(this.formGroup)) {
        return null;
      }

      const values = split(control.value, ',')?.filter(item => {
        return !isEmpty(item);
      });
      const regAll = /^[a-zA-Z0-9~!@%#$&\"\'\(\)\*\+\-\.\/\:\;\<\=\>\?\[\\\]\^\_\`\{\|\}\u0020]+$/;
      for (let i = 0; i < size(values); i++) {
        const value = values[i];
        if (!regAll.test(value) || value.length > 127) {
          return { invalidExtension: { value: control.value } };
        }
        if (
          value === '*' ||
          (value.indexOf('*') !== -1 && value.indexOf('*') !== value.length - 1)
        ) {
          return {
            invalidExtension: {
              value: control.value
            }
          };
        }
      }
      return null;
    };
  }

  validPath(): ValidatorFn {
    return (control: AbstractControl): { [key: string]: any } | null => {
      if (
        !trim(control.value) ||
        size(trim(control.value)) !== size(control.value)
      ) {
        return { pathError: { value: control.value } };
      }
      const values = split(control.value, ',')?.filter(item => {
        return !isEmpty(item);
      });
      for (let i = 0; i < size(values); i++) {
        const value = values[i];
        if (
          !CommonConsts.REGEX.templatLinuxPath.test(value) ||
          value.length > 2048
        ) {
          return { pathError: { value: control.value } };
        }
        if (includes(['proc', 'dev', 'run'], value.split('/')[1])) {
          return { unsupportPathError: { value: control.value } };
        }
      }
      return null;
    };
  }

  onOK(): Observable<void> {
    return new Observable<void>((observer: Observer<void>) => {
      const params = {
        content: this.formGroup.value.name,
        type: this.formGroup.value.type
      };
      this.backupCopyWhitelistService
        .createWhiteListItem({ createWhiteListRequest: params })
        .subscribe({
          next: () => {
            observer.next();
            observer.complete();
          },
          error: () => {
            observer.error(null);
            observer.complete();
          }
        });
    });
  }
}
