import { Component } from '@angular/core';
import { DataMap, I18NService, ResourceType } from 'app/shared';

@Component({
  selector: 'aui-copy-data-virtualization-demo',
  templateUrl: './copy-data-virtualization-demo.component.html',
  styleUrls: ['./copy-data-virtualization-demo.component.less']
})
export class CopyDataVirtualizationDemoComponent {
  header = this.i18n.get('虚拟化Demo');
  resourceType = ResourceType.VirtualDemo;
  childResourceType = [DataMap.Resource_Type.VirtualDemoVm.value];

  constructor(private i18n: I18NService) {}
}
