import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { HssvInforComponent } from './hssv-infor.component';

const routes: Routes = [
  {
    path: '',
    component: HssvInforComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class InforHSSVRoutingModule { }
