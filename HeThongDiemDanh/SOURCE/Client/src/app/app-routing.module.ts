import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { AdminComponent } from './theme/layout/admin/admin.component';
import { AuthComponent } from './theme/layout/auth/auth.component';
import { AuthSigninComponent} from './demo/pages/authentication/auth-signin/auth-signin.component';
import { HSSVModule } from './demo/pages/hssv/hssv.module';
import { HssvComponent } from './theme/layout/hssv/hssv.component';
import { GvComponent } from './theme/layout/gv/gv.component';
import { LoggedIn, AuthGuard } from './services/Auth.service';

const routes: Routes = [
  {
    path: '',
    component: AuthComponent,
    //canActivate: [LoggedIn],
    children: [
      {
        path: '',
        redirectTo: 'login',
        pathMatch: 'full'
      },
      {
        path: 'login',
        loadChildren: () => import('./demo/pages/authentication/auth-signin/auth-signin.module').then(m=>m.AuthSigninModule)
      }
    ]
  },
  {
    path: 'gv',
    component: GvComponent,
    //canActivate: [AuthGuard],
    children: [
      {
        path: 'tables',
        loadChildren: () => import('./demo/pages/gv/gv.module').then(m => m.GVModule)
      }
    ]
  },
  {
    path: 'hssv',
    component: HssvComponent,
    //canActivate: [AuthGuard],
    children: [
      {
        path: 'tables',
        loadChildren: () => import ('./demo/pages/hssv/hssv.module').then(m => m.HSSVModule)
      }
    ]
  },
  {
    path: 'admin',
    component: AdminComponent,
    //canActivate: [AuthGuard],
    children: [
      {
        path: 'tables',
        loadChildren: () => import('./demo/pages/tables/tables.module').then(m => m.TablesModule)
      }
    ]
  }
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }
