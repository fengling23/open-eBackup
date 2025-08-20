import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { VirtualizationBaseModule } from 'app/business/protection/virtualization/virtualization-base/virtualization-base.module';
import { DemoRegisterComponent } from 'app/business/protection/virtualization/virtualization-demo/demo-register/demo-register.component';
import { DemoRegisterModule } from 'app/business/protection/virtualization/virtualization-demo/demo-register/demo-register.module';
import { BaseInfoModule } from 'app/shared/components/base-info/base-info.module';

import { VirtualizationDemoRoutingModule } from './virtualization-demo-routing.module';
import { VirtualizationDemoComponent } from './virtualization-demo.component';
import { DemoSummaryComponent } from './demo-summary/demo-summary.component';

@NgModule({
  declarations: [VirtualizationDemoComponent, DemoSummaryComponent],
  imports: [
    CommonModule,
    VirtualizationDemoRoutingModule,
    VirtualizationBaseModule,
    DemoRegisterModule,
    BaseInfoModule
  ]
})
export class VirtualizationDemoModule {}
