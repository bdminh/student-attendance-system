import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';

import { NgbModule } from '@ng-bootstrap/ng-bootstrap';
import { MatPaginatorModule} from '@angular/material/paginator';
import { MatSortModule} from '@angular/material/sort';
import { MatInputModule} from '@angular/material/input';
import { MatFormFieldModule} from '@angular/material/form-field';
import { MatTableExporterModule } from 'mat-table-exporter';
import { MatButtonModule} from '@angular/material/button';
import { MatTableModule} from '@angular/material/table';
import { FormsModule } from '@angular/forms';
import { MatDialogModule } from '@angular/material/dialog';
import { MatDatepickerModule} from '@angular/material/datepicker';
import { MatSelectModule } from '@angular/material/select';
import { FileSaverModule } from 'ngx-filesaver';

import { StatisticByDayGVRoutingModule } from './gv-statistic-by-day-routing.module';
import { GvStatisticByDayComponent } from './gv-statistic-by-day.component';
import { SharedModule } from '../../../../theme/shared/shared.module';

@NgModule({
  imports: [
    CommonModule,
    StatisticByDayGVRoutingModule,
    SharedModule,
    MatTableModule,
    MatPaginatorModule,
    MatSortModule,
    MatFormFieldModule,
    MatInputModule,
    MatTableExporterModule,
    MatButtonModule,
    NgbModule,
    FormsModule,
    MatDialogModule,
    MatDatepickerModule,
    MatSelectModule,
    FileSaverModule
  ],
  declarations: [
    GvStatisticByDayComponent
  ],
  entryComponents: [
    MatDialogModule
  ]
})
export class StatisticByDayGVModule { }
