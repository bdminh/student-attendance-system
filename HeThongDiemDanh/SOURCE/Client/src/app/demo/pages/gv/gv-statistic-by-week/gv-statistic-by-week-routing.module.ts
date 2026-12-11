import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { GvStatisticByWeekComponent } from './gv-statistic-by-week.component';

const routes: Routes = [
  {
    path: '',
    component: GvStatisticByWeekComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class StatisticByWeekGVRoutingModule { }