import { Component } from '@angular/core';
import { DataMap } from 'app/shared';

@Component({
  selector: 'aui-demo-summary',
  templateUrl: './demo-summary.component.html',
  styleUrls: ['./demo-summary.component.less']
})
export class DemoSummaryComponent {
  sourceType;
  source;
  initDetailData(data: any) {
    this.sourceType = data.sub_type || data.subType;
    this.source = data;
  }
}
