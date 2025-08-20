import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { VirtualizationDemoComponent } from './virtualization-demo.component';

const routes: Routes = [
  {
    path: '',
    component: VirtualizationDemoComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class VirtualizationDemoRoutingModule {}
