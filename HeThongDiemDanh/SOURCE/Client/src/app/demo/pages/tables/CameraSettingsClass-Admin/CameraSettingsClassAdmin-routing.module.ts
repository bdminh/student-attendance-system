import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import {CameraSettingsClassAdminComponent} from './CameraSettingsClassAdmin.component';

const routes: Routes = [
  {
    path: '',
    component: CameraSettingsClassAdminComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class CameraSettingsClassAdminRoutingModule { }
