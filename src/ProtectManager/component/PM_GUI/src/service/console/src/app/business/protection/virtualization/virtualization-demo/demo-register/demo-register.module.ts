import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { BaseModule } from 'app/shared';
import { DemoRegisterComponent } from './demo-register.component';

@NgModule({
  declarations: [DemoRegisterComponent],
  imports: [CommonModule, BaseModule]
})
export class DemoRegisterModule {}
