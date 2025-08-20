import { Component } from '@angular/core';
import { ResourceType } from 'app/shared';

@Component({
  selector: 'aui-virtualization-demo',
  templateUrl: './virtualization-demo.component.html',
  styleUrls: ['./virtualization-demo.component.less']
})
export class VirtualizationDemoComponent {
  type = ResourceType.VirtualDemo;
}
