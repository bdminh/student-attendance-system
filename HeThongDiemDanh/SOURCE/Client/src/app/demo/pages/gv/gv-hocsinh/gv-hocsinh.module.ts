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
import { MatSelectModule } from '@angular/material/select';

import { HocSinhGVRoutingModule } from './gv-hocsinh-routing.module';
import { GvHocsinhComponent } from './gv-hocsinh.component';
import { SharedModule } from '../../../../theme/shared/shared.module';

@NgModule({
  imports: [
    CommonModule,
    HocSinhGVRoutingModule ,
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
    MatSelectModule
  ],
  declarations: [
    GvHocsinhComponent
  ],
  entryComponents: [
    MatDialogModule
  ]
})
export class HocSinhGVModule { }
