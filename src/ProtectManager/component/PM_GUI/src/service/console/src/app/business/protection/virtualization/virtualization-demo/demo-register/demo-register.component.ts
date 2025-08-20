import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormControl, FormGroup } from '@angular/forms';
import {
  BaseUtilService,
  ClientManagerApiService,
  DataMap,
  ProtectedEnvironmentApiService,
  ResourceType
} from 'app/shared';
import { cacheGuideResource } from 'app/shared/consts/guide-config';
import { AppUtilsService } from 'app/shared/services/app-utils.service';
import { each, includes, isEmpty, map, toNumber } from 'lodash';
import { Observable, Observer } from 'rxjs';

@Component({
  selector: 'aui-demo-register',
  templateUrl: './demo-register.component.html',
  styleUrls: ['./demo-register.component.less']
})
export class DemoRegisterComponent implements OnInit {
  formGroup: FormGroup;
  hostOptions = [];
  constructor(
    private fb: FormBuilder,
    private appUtilsService: AppUtilsService,
    private clientManagerApiService: ClientManagerApiService,
    private protectedEnvironmentApiService: ProtectedEnvironmentApiService,
    public baseUtilService: BaseUtilService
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
      agents: new FormControl([], {
        validators: [this.baseUtilService.VALID.required()]
      }),
      ip: new FormControl('', {
        validators: [
          this.baseUtilService.VALID.required(),
          this.baseUtilService.VALID.ipv4()
        ]
      }),
      port: new FormControl(333, {
        validators: [
          this.baseUtilService.VALID.required(),
          this.baseUtilService.VALID.integer(),
          this.baseUtilService.VALID.rangeValue(1, 65535)
        ]
      }),
      userName: new FormControl('', {
        validators: [this.baseUtilService.VALID.required()]
      }),
      password: new FormControl('', {
        validators: [this.baseUtilService.VALID.required()]
      })
    });
  }

  getHostOptions() {
    const extParams = {
      conditions: JSON.stringify({
        pluginType: `${DataMap.Resource_Type.VirtualDemo.value}Plugin`
      })
    };
    this.appUtilsService.getResourceByRecursion(
      extParams,
      params => this.clientManagerApiService.queryAgentListInfoUsingGET(params),
      resource => {
        this.hostOptions = map(resource, item => ({
          ...item,
          key: item.uuid,
          value: item.uuid,
          label: `${item.name}(${item.endpoint})`,
          isLeaf: true
        }));
      }
    );
  }

  getParams() {
    return {
      name: this.formGroup.value.name,
      type: ResourceType.VirtualDemo,
      subType: ResourceType.VirtualDemo,
      endpoint: this.formGroup.value.ip,
      port: this.formGroup.value.port,
      auth: {
        authType: 1,
        authKey: this.formGroup.value.userName,
        authPwd: this.formGroup.value.password,
        extendInfo: {}
      },
      extendInfo: {},
      dependencies: {
        agents: map(this.formGroup.value.agents, item => {
          return { uuid: item };
        }),
        '-agents': []
      }
    };
  }

  onOK(): Observable<any> {
    return this.protectedEnvironmentApiService.RegisterProtectedEnviroment({
      RegisterProtectedEnviromentRequestBody: this.getParams()
    });
  }
}
