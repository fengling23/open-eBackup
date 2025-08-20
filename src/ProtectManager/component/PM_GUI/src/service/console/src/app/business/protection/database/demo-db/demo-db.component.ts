import { Component, OnInit } from '@angular/core';
import { DemoDbRegisterComponent } from 'app/business/protection/database/demo-db/demo-db-register/demo-db-register.component';
import { TemplateParams } from 'app/business/protection/host-app/database-template/database-template.component';
import { DataMap } from 'app/shared';
@Component({
  selector: 'aui-demo-db',
  templateUrl: './demo-db.component.html',
  styleUrls: ['./demo-db.component.less']
})
export class DemoDbComponent implements OnInit {
  activeIndex = DataMap.Resource_Type.DBDemo.value;
  dataMap = DataMap;
  config: TemplateParams;
  ngOnInit() {
    this.config = {
      activeIndex: DataMap.Resource_Type.DBDemo.value,
      tableCols: [
        'uuid',
        'name',
        'linkStatus',
        'customAgentId',
        'customAgentName',
        'subType',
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
        'connectivityTest',
        'modify',
        'deleteResource'
      ],
      registerComponent: DemoDbRegisterComponent
    };
  }
}
