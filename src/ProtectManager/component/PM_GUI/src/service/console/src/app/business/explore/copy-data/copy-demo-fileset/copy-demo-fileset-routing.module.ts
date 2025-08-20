import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { CopyDemoFilesetComponent } from 'app/business/explore/copy-data/copy-demo-fileset/copy-demo-fileset.component';

const routes: Routes = [
  {
    path: '',
    component: CopyDemoFilesetComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class CopyDemoFilesetRoutingModule {}
