import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { TabsModule } from '@iux/live';
import { DatabaseTemplateModule } from 'app/business/protection/host-app/database-template/database-template.module';
import { DemoFilesetRegisterComponent } from 'app/business/protection/host-app/demo-fileset/demo-fileset-register/demo-fileset-register.component';
import { BaseModule } from 'app/shared';
import { DemoFilesetRoutingModule } from './demo-fileset-routing.module';
import { DemoFilesetComponent } from './demo-fileset.component';

@NgModule({
  declarations: [DemoFilesetComponent, DemoFilesetRegisterComponent],
  imports: [
    CommonModule,
    DemoFilesetRoutingModule,
    BaseModule,
    DatabaseTemplateModule,
    TabsModule
  ]
})
export class DemoFilesetModule {}
