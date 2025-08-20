import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { DemoDbRegisterModule } from 'app/business/protection/database/demo-db/demo-db-register/demo-db-register.module';
import { DatabaseTemplateModule } from 'app/business/protection/host-app/database-template/database-template.module';
import { BaseModule } from 'app/shared';
import { DemoDbRoutingModule } from './demo-db-routing.module';
import { DemoDbComponent } from './demo-db.component';

@NgModule({
  declarations: [DemoDbComponent],
  imports: [
    CommonModule,
    DemoDbRoutingModule,
    DemoDbRegisterModule,
    DatabaseTemplateModule,
    BaseModule
  ]
})
export class DemoDbModule {}
