import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { CopyDemoDbComponent } from 'app/business/explore/copy-data/copy-demo-db/copy-demo-db.component';

const routes: Routes = [
  {
    path: '',
    component: CopyDemoDbComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class CopyDemoDbRoutingModule {}
