import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { GvHocsinhComponent } from './gv-hocsinh.component';

const routes: Routes = [
  {
    path: '',
    component: GvHocsinhComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class HocSinhGVRoutingModule { }
