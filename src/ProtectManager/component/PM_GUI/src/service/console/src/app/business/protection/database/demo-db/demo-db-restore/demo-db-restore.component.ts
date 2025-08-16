import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup } from '@angular/forms';
import { RestoreApiV2Service } from 'app/shared';
import { RestoreRequest } from 'app/shared/api/models/restore-request';
import { Observable, Observer } from 'rxjs';

@Component({
  selector: 'aui-demo-db-restore',
  templateUrl: './demo-db-restore.component.html',
  styleUrls: ['./demo-db-restore.component.less']
})
export class DemoDbRestoreComponent implements OnInit {
  formGroup: FormGroup;
  constructor(
    private fb: FormBuilder,
    private restoreV2Service: RestoreApiV2Service
  ) {}

  ngOnInit() {}

  initForm() {
    this.formGroup = this.fb.group({});
  }

  restore(): Observable<any> {
    const params: RestoreRequest = {
      copyId: '副本ID',
      restoreType: 'CR',
      targetLocation: 'new',
      targetEnv: '目标环境ID',
      targetObject: '目标数据库ID',
      extendInfo: {}
    };
    return this.restoreV2Service.CreateRestoreTask({
      CreateRestoreTaskRequestBody: params
    });
  }
}
