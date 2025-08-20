import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { CopyDataVirtualizationDemoComponent } from './copy-data-virtualization-demo.component';

const routes: Routes = [
  {
    path: '',
    component: CopyDataVirtualizationDemoComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class CopyDataVirtualizationDemoRoutingModule {}
