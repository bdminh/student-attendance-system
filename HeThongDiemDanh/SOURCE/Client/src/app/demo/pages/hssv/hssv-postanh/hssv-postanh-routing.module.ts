import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { HssvPostanhComponent } from './hssv-postanh.component';

const routes: Routes = [
  {
    path: '',
    component: HssvPostanhComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class PostAnhHSSVRoutingModule { }
