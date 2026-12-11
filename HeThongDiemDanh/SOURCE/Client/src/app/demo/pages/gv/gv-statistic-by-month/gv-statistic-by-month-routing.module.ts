import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { GvStatisticByMonthComponent } from './gv-statistic-by-month.component';

const routes: Routes = [
  {
    path: '',
    component: GvStatisticByMonthComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class StatisticByMonthGVRoutingModule { }