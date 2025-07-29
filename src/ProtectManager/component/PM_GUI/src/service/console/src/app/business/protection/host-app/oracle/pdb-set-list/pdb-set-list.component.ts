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
import { RegisterPdbComponent } from 'app/business/protection/host-app/oracle/pdb-set-list/register-pdb/register-pdb.component';
import { DataMap } from 'app/shared';

@Component({
  selector: 'aui-pdb-set-list',
  templateUrl: './pdb-set-list.component.html',
  styleUrls: ['./pdb-set-list.component.less']
})
export class PdbSetListComponent implements OnInit {
  pdbListConfig;
  ngOnInit() {
    this.pdbListConfig = {
      activeIndex: DataMap.Resource_Type.oraclePDB.value,
      tableCols: [
        'uuid',
        'name',
        'linkStatus',
        'customAgentId',
        'customAgentName',
        'parentName',
        'environmentEndpoint',
        'osType',
        'isPdb',
        'version',
        'sla_name',
        'sla_compliance',
        'protectionStatus',
        'operation'
      ],
      tableOpts: [
        'register',
        'protect',
        'modifyProtect',
        'removeProtection',
        'activeProtection',
        'deactiveProtection',
        'recovery',
        'manualBackup',
        'modify',
        'deleteResource'
      ],
      registerComponent: RegisterPdbComponent
    };
  }
}
