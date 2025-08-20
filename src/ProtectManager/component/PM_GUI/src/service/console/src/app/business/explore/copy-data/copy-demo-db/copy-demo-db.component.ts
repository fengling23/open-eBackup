import { Component } from '@angular/core';
import { DataMap, I18NService, ResourceType } from 'app/shared';

@Component({
  selector: 'aui-copy-demo-db',
  templateUrl: './copy-demo-db.component.html',
  styleUrls: ['./copy-demo-db.component.less']
})
export class CopyDemoDbComponent {
  header = this.i18n.get('数据库Demo');
  resourceType = ResourceType.DB_DEMO;
  childResourceType = [DataMap.Resource_Type.DBDemo.value];

  constructor(private i18n: I18NService) {}
}
