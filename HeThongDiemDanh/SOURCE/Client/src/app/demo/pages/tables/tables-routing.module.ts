import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';

const routes: Routes = [
  {
    path: '',
    children: [
      {
        path: 'cameraclass',
        loadChildren: () => import('./CameraSettingsClass-Admin/CameraSettingsClassAdmin.module').then(m => m.CameraSettingsClassAdminModule)
      },
      {
        path: 'cameratime',
        loadChildren: () => import('./camera-settings-time-admin/camera-settings-time-admin.module').then(m => m.CameraSettingsTimeAdminModule)
      },
      {
        path: 'taikhoan',
        loadChildren: () => import('./tai-khoan-admin/tai-khoan-admin.module').then(m => m.TaiKhoanAdminModule)
      }
    ]
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class TablesRoutingModule { }
