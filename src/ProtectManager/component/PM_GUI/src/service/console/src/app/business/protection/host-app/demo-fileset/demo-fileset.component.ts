import { Component, OnInit } from '@angular/core';
import { TemplateParams } from 'app/business/protection/host-app/database-template/database-template.component';
import { DemoFilesetRegisterComponent } from 'app/business/protection/host-app/demo-fileset/demo-fileset-register/demo-fileset-register.component';
import { DataMap } from 'app/shared';
import { CreateFilesetTemplateComponent } from '../fileset/fileset-template-list/create-fileset-template/create-fileset-template.component';

@Component({
  selector: 'aui-demo-fileset',
  templateUrl: './demo-fileset.component.html',
  styleUrls: ['./demo-fileset.component.less']
})
export class DemoFilesetComponent implements OnInit {
  config: TemplateParams;

  ngOnInit() {
    this.config = {
      activeIndex: DataMap.Resource_Type.FilesetDemo.value,
      tableCols: [
        'uuid',
        'name',
        'linkStatus',
        'customAgentId',
        'customAgentName',
        'environmentName',
        'sla_name',
        'sla_compliance',
        'protectionStatus',
        'authorizedUser',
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
        'connectivityTest',
        'modify',
        'modifyUser',
        'deleteResource'
      ],
      registerComponent: DemoFilesetRegisterComponent
    };
  }
}
