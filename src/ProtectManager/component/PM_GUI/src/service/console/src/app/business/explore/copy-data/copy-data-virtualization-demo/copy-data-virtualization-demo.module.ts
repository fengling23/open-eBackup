import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';

import { CopyDataVirtualizationDemoRoutingModule } from './copy-data-virtualization-demo-routing.module';
import { CopyDataVirtualizationDemoComponent } from './copy-data-virtualization-demo.component';

@NgModule({
  declarations: [CopyDataVirtualizationDemoComponent],
  imports: [CommonModule, CopyDataVirtualizationDemoRoutingModule]
})
export class CopyDataVirtualizationDemoModule {}
