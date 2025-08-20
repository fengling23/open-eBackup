import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CopyResourceListModule } from 'app/business/explore/copy-data/copy-resource-list/copy-resource-list.module';

import { CopyDataVirtualizationDemoRoutingModule } from './copy-data-virtualization-demo-routing.module';
import { CopyDataVirtualizationDemoComponent } from './copy-data-virtualization-demo.component';

@NgModule({
  declarations: [CopyDataVirtualizationDemoComponent],
  imports: [
    CommonModule,
    CopyDataVirtualizationDemoRoutingModule,
    CopyResourceListModule
  ]
})
export class CopyDataVirtualizationDemoModule {}
