import { Component, OnInit } from '@angular/core';
import { DataMap, I18NService, ResourceType } from 'app/shared';
@Component({
  selector: 'aui-copy-demo-fileset',
  templateUrl: './copy-demo-fileset.component.html',
  styleUrls: ['./copy-demo-fileset.component.less']
})
export class CopyDemoFilesetComponent implements OnInit {
  header = this.i18n.get('文件集Demo');
  resourceType = ResourceType.FILESET_DEMO;
  childResourceType = [DataMap.Resource_Type.FilesetDemo.value];

  constructor(private i18n: I18NService) {}

  ngOnInit(): void {}
}
