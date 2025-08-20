import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { VirtualizationBaseModule } from 'app/business/protection/virtualization/virtualization-base/virtualization-base.module';
import { DemoRegisterComponent } from 'app/business/protection/virtualization/virtualization-demo/demo-register/demo-register.component';
import { DemoRegisterModule } from 'app/business/protection/virtualization/virtualization-demo/demo-register/demo-register.module';

import { VirtualizationDemoRoutingModule } from './virtualization-demo-routing.module';
import { VirtualizationDemoComponent } from './virtualization-demo.component';

@NgModule({
  declarations: [VirtualizationDemoComponent],
  imports: [
    CommonModule,
    VirtualizationDemoRoutingModule,
    VirtualizationBaseModule,
    DemoRegisterModule
  ]
})
export class VirtualizationDemoModule {}
