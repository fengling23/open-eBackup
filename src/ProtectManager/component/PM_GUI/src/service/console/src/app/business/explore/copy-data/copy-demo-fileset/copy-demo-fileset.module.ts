import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CopyResourceListModule } from 'app/business/explore/copy-data/copy-resource-list/copy-resource-list.module';
import { SubAppCardModule } from 'app/shared/components/sub-app-card/sub-app-card.module';

import { CopyDemoFilesetRoutingModule } from './copy-demo-fileset-routing.module';
import { CopyDemoFilesetComponent } from './copy-demo-fileset.component';

@NgModule({
  declarations: [CopyDemoFilesetComponent],
  imports: [
    CommonModule,
    CopyDemoFilesetRoutingModule,
    SubAppCardModule,
    CopyResourceListModule
  ]
})
export class CopyDemoFilesetModule {}
