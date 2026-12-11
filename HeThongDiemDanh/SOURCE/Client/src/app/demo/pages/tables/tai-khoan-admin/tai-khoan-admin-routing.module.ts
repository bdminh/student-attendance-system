import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { TaiKhoanAdminComponent } from './tai-khoan-admin.component';

const routes: Routes = [
  {
    path: '',
    component: TaiKhoanAdminComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class TaiKhoanAdminRoutingModule { }
