import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { DemoFilesetComponent } from './demo-fileset.component';

const routes: Routes = [
  {
    path: '',
    component: DemoFilesetComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class DemoFilesetRoutingModule {}
