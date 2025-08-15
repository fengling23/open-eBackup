import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup } from '@angular/forms';
import { RestoreApiV2Service } from 'app/shared';
import { RestoreRequest } from 'app/shared/api/models/restore-request';
import { Observable, Observer } from 'rxjs';

@Component({
  selector: 'aui-demo-fileset-restore',
  templateUrl: './demo-fileset-restore.component.html',
  styleUrls: ['./demo-fileset-restore.component.less']
})
export class DemoFilesetRestoreComponent implements OnInit {
  formGroup: FormGroup;
  constructor(
    private restoreV2Service: RestoreApiV2Service,
    private fb: FormBuilder
  ) {}

  ngOnInit() {
    this.initForm();
  }

  initForm() {
    this.formGroup = this.fb.group({});
  }

  restore(): Observable<any> {
    const params: RestoreRequest = {
      copyId: '副本ID',
      restoreType: 'CR',
      targetEnv: '目标环境ID',
      targetLocation: 'new',
      targetObject: 'C:\\'
    };
    return this.restoreV2Service.CreateRestoreTask({
      CreateRestoreTaskRequestBody: params
    });
  }
}
