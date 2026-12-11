import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';

const routes: Routes = [
  {
    path: '',
    children: [
      {
        path: 'infor',
        loadChildren: () => import('./hssv-infor/hssv-infor.module').then(m => m.InforHSSVModule)
      },
      {
        path: 'uploadimage',
        loadChildren: () => import('./hssv-postanh/hssv-postanh.module').then(m => m.PostAnhHSSVModule)
      }
    ]
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class HSSVRoutingModule { }
