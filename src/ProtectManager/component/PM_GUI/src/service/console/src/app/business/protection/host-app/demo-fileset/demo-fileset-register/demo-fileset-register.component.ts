import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormControl, FormGroup } from '@angular/forms';
import {
  BaseUtilService,
  ClientManagerApiService,
  CommonConsts,
  DataMap,
  getMultiHostOps,
  MultiCluster,
  ProtectedResourceApiService
} from 'app/shared';
import { AppUtilsService } from 'app/shared/services/app-utils.service';
import { each, filter, isEmpty, isNumber, set, trim } from 'lodash';

@Component({
  selector: 'aui-demo-fileset-register',
  templateUrl: './demo-fileset-register.component.html',
  styleUrls: ['./demo-fileset-register.component.less']
})
export class DemoFilesetRegisterComponent implements OnInit {
  formGroup: FormGroup;
  hostOptions = [];

  constructor(
    private fb: FormBuilder,
    public baseUtilService: BaseUtilService,
    private protectedResourceApiService: ProtectedResourceApiService,
    private appUtilsService: AppUtilsService,
    private clientManagerApiService: ClientManagerApiService
  ) {}

  ngOnInit() {
    this.initForm();
    this.getHosts();
  }

  initForm() {
    this.formGroup = this.fb.group({
      name: new FormControl(' ', {
        validators: [
          this.baseUtilService.VALID.name(),
          this.baseUtilService.VALID.required()
        ]
      }),
      client: new FormControl('', {
        validators: [this.baseUtilService.VALID.required()]
      })
    });
  }

  getHosts() {
    const extParams = {
      conditions: JSON.stringify({
        pluginType: `${DataMap.Resource_Type.fileset.value}Plugin`
      })
    };
    this.appUtilsService.getResourceByRecursion(
      extParams,
      params => this.clientManagerApiService.queryAgentListInfoUsingGET(params),
      resource => {
        this.hostOptions = resource.map(item => ({
          ...item,
          key: item.uuid,
          value: item.uuid,
          label: `${item.name}(${item.endpoint})`,
          isLeaf: true
        }));
      }
    );
  }

  onOK() {
    return this.protectedResourceApiService.CreateResource({
      CreateResourceRequestBody: {
        name: this.formGroup.get('name').value,
        type: 'Fileset',
        subType: DataMap.Resource_Type.FilesetDemo.value,
        parentUuid: this.formGroup.value.client
      }
    });
  }
}
