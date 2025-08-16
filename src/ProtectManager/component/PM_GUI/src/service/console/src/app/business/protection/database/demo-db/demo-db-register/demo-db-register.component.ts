import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormControl, FormGroup } from '@angular/forms';
import {
  BaseUtilService,
  ClientManagerApiService,
  DataMap,
  DataMapService,
  I18NService,
  InstanceType,
  ProtectedResourceApiService
} from 'app/shared';
import { ProtectedResourceRequest } from 'app/shared/api/models/protected-resource-request';
import { AppUtilsService } from 'app/shared/services/app-utils.service';
import { DrawModalService } from 'app/shared/services/draw-modal.service';
import { each } from 'lodash';
import { Observable, Observer } from 'rxjs';

@Component({
  selector: 'aui-demo-db-register',
  templateUrl: './demo-db-register.component.html',
  styleUrls: ['./demo-db-register.component.less']
})
export class DemoDbRegisterComponent implements OnInit {
  formGroup: FormGroup;
  hostOptions = [];
  constructor(
    public baseUtilService: BaseUtilService,
    public dataMapService: DataMapService,
    private fb: FormBuilder,
    private appUtilsService: AppUtilsService,
    private clientManagerApiService: ClientManagerApiService,
    private protectedResourceApiService: ProtectedResourceApiService
  ) {}

  ngOnInit() {
    this.initForm();
    this.getHostOptions();
  }

  initForm() {
    this.formGroup = this.fb.group({
      name: new FormControl('', {
        validators: [this.baseUtilService.VALID.name()]
      }),
      client: new FormControl('', [this.baseUtilService.VALID.required()])
    });
  }

  getHostOptions() {
    const extParams = {
      conditions: JSON.stringify({
        pluginType: `${DataMap.Resource_Type.oracle.value}Plugin`
      })
    };
    this.appUtilsService.getResourceByRecursion(
      extParams,
      params => this.clientManagerApiService.queryAgentListInfoUsingGET(params),
      resource => {
        const hostArray = [];
        each(resource, item => {
          hostArray.push({
            ...item,
            key: item.uuid,
            value: item.uuid,
            label: `${item.name}(${item.endpoint})`,
            isLeaf: true
          });
        });
        this.hostOptions = [...hostArray];
      }
    );
  }

  onOK(): Observable<any> {
    if (this.formGroup.invalid) {
      return;
    }
    const params: any = {
      name: this.formGroup.value.name,
      type: 'Database',
      subType: DataMap.Resource_Type.DBDemo.value,
      parentUuid: this.formGroup.value.client,
      extendInfo: {
        hostId: this.formGroup.value.client
      },
      dependencies: {
        agents: [{ uuid: this.formGroup.value.client }]
      },
      auth: {
        authType: 0,
        extendInfo: {}
      }
    };
    return this.protectedResourceApiService.CreateResource({
      CreateResourceRequestBody: params
    });
  }
}
