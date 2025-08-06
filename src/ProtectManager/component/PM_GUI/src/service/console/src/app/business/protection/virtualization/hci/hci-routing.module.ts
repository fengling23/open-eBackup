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
<<<<<<<< HEAD:src/ProtectManager/component/PM_GUI/src/service/console/src/app/business/protection/virtualization/hci/hci-routing.module.ts
import { Routes, RouterModule } from '@angular/router';
import { HCIComponent } from './hci.component';

const routes: Routes = [{ path: '', component: HCIComponent }];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class HCIRoutingModule {}
========
import { CommonModule } from '@angular/common';
import { CheckUpdateAgentComponent } from './check-update-agent.component';
import { BaseModule } from 'app/shared';

@NgModule({
  declarations: [CheckUpdateAgentComponent],
  imports: [CommonModule, BaseModule]
})
export class CheckUpdateAgentModule {}
>>>>>>>> b3a063fea3b23565dbf0c3746b6856322d3c05fb:src/ProtectManager/component/PM_GUI/src/service/console/src/app/business/protection/host-app/host/check-update-agent/check-update-agent.module.ts
