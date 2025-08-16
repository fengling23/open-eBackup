import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { BaseModule } from 'app/shared';
import { AgentSelectModule } from 'app/shared/components/agent-select/agent-select.module';
import { DemoDbRegisterComponent } from './demo-db-register.component';

@NgModule({
  declarations: [DemoDbRegisterComponent],
  imports: [CommonModule, BaseModule, AgentSelectModule]
})
export class DemoDbRegisterModule {}
