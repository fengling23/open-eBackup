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
import { DataMap, I18NService, ResourceType } from 'app/shared';

@Component({
  selector: 'aui-sangfor',
  templateUrl: './sangfor.component.html',
  styleUrls: ['./sangfor.component.less']
})
export class SangforComponent implements OnInit {
  header = this.i18n.get('common_sangfor_label');
  resourceType = ResourceType.VM;
  childResourceType = [DataMap.Resource_Type.sangforVm.value];

  constructor(private i18n: I18NService) {}

  ngOnInit(): void {}
}
