import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CopyDemoDbRoutingModule } from 'app/business/explore/copy-data/copy-demo-db/copy-demo-db-routing.module';
import { CopyResourceListModule } from 'app/business/explore/copy-data/copy-resource-list/copy-resource-list.module';
import { CopyDemoDbComponent } from './copy-demo-db.component';

@NgModule({
  declarations: [CopyDemoDbComponent],
  imports: [CommonModule, CopyDemoDbRoutingModule, CopyResourceListModule]
})
export class CopyDemoDbModule {}
