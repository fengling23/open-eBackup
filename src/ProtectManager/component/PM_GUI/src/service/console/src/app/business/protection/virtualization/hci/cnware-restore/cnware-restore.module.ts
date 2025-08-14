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
import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
<<<<<<<< HEAD:src/ProtectManager/component/PM_GUI/src/service/console/src/app/business/protection/virtualization/hci/cnware-restore/cnware-restore.module.ts
import { CnwareRestoreComponent } from './cnware-restore.component';
import { BaseModule } from 'app/shared';
import { ProTableModule } from 'app/shared/components/pro-table';
import { AlertModule } from '@iux/live';

@NgModule({
  declarations: [CnwareRestoreComponent],
  imports: [CommonModule, BaseModule, ProTableModule, AlertModule]
})
export class CnwareRestoreModule {}
========
import { StorageAdvancedComponent } from './storage-advanced.component';
import { BaseModule } from 'app/shared';
import { AdvancedParameterModule } from '../../nas-shared/advanced-parameter/advanced-parameter.module';

@NgModule({
  declarations: [StorageAdvancedComponent],
  imports: [CommonModule, BaseModule, AdvancedParameterModule]
})
export class StorageAdvancedModule {}
>>>>>>>> b3a063fea3b23565dbf0c3746b6856322d3c05fb:src/ProtectManager/component/PM_GUI/src/service/console/src/app/business/protection/storage/storage-device-info/storage-advanced/storage-advanced.module.ts
