import { NgModule } from '@angular/core';
import { Routes, RouterModule } from '@angular/router';
import { GvStatisticByDayComponent } from './gv-statistic-by-day.component';

const routes: Routes = [
  {
    path: '',
    component: GvStatisticByDayComponent
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class StatisticByDayGVRoutingModule { }
