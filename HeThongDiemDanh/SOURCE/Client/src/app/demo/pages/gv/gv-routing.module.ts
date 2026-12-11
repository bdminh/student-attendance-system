import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';

const routes: Routes = [
  {
    path: '',
    children: [
      {
        path: 'hocsinh',
        loadChildren: () => import('./gv-hocsinh/gv-hocsinh.module').then(m => m.HocSinhGVModule)
      },
      {
        path: 'diemdanh',
        loadChildren: () => import('./gv-diemdanh/gv-diemdanh.module').then(m => m.DiemDanhGVModule)
      },
      {
        path: 'statisticbyday',
        loadChildren: () => import('./gv-statistic-by-day/gv-statistic-by-day.module').then(m => m.StatisticByDayGVModule)
      },
      {
        path: 'statisticbymonth',
        loadChildren: () => import('./gv-statistic-by-month/gv-statistic-by-month.module').then(m => m.StatisticByMonthGVModule)
      },
      {
        path: 'statisticbyweek',
        loadChildren: () => import('./gv-statistic-by-week/gv-statistic-by-week.module').then(m => m.StatisticByWeekGVModule)
      }
    ]
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class GVRoutingModule { }
