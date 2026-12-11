import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { GvDiemdanhComponent } from './gv-diemdanh.component';

const routes: Routes = [
  {
    path: '',
    component: GvDiemdanhComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class DiemDanhGVRoutingModule { }
