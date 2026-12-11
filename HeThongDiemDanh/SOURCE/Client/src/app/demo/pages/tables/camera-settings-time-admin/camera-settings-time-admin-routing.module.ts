import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { CameraSettingsTimeAdminComponent } from './camera-settings-time-admin.component';

const routes: Routes = [
  {
    path: '',
    component: CameraSettingsTimeAdminComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class CameraSettingsTimeAdminRoutingModule { }