import { Component, OnInit, ViewChild } from "@angular/core";
import { GV_StatisticByMonthService } from "../../../../services/GV_StatisticByMonth.service";
import { StatisticByMonth, StatisticByMonthByStudent, StatisticByMonthBySubject } from "../../../../DataSource/GV_StatisticByMonth";
import { ListSubject, DSLop } from "../../../../DataSource/GV_StatisticByMonth";
import { CheckAuthentication } from '../../../../services/Auth.service';
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";
import { saveAs as importedSaveAs} from "file-saver";

@Component({
  selector: 'app-gv-statistic-by-month',
  templateUrl: './gv-statistic-by-month.component.html',
  styleUrls: ['./gv-statistic-by-month.component.scss']
})
export class GvStatisticByMonthComponent implements OnInit {

  DSSubject: ListSubject[]
  DSLop: DSLop[]
  selected: { malop: string }
  date = new Date();

  //dùng để get StatisticByDay
  ELEMENT_DATA: StatisticByMonth[]; //class
  displayedColumns: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "date",
    "time",
    "subject",
    "status",
    "nhanxet",
  ];

  dataSource = new MatTableDataSource<StatisticByMonth>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  //dùng để get StatisticByMonthBySubject
  ELEMENT_DATA_1: StatisticByMonthBySubject[]; //class
  displayedColumns_1: string[] = [
    "date",
    "time",
    "subject",
    "slc",
    "slv"
  ];

  dataSource_1 = new MatTableDataSource<StatisticByMonthBySubject>(this.ELEMENT_DATA_1);

   @ViewChild('MatPaginator_1', { static: true }) paginator_1: MatPaginator;
   @ViewChild('MatSort_1', { static: true }) sort_1: MatSort;

  //dùng để get StatisticByMonthByStudent
  ELEMENT_DATA_2: StatisticByMonthByStudent[]; //class
  displayedColumns_2: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "subject",
    "slv",
    "slc"
  ];

  dataSource_2 = new MatTableDataSource<StatisticByMonthByStudent>(this.ELEMENT_DATA_2);

  @ViewChild('MatPaginator_2', { static: true }) paginator_2: MatPaginator;
  @ViewChild('MatSort_2', { static: true }) sort_2: MatSort;

  constructor(
    private service: GV_StatisticByMonthService,
    private checkAuthentication: CheckAuthentication,
    public dialog: MatDialog
  ) { }

  ngOnInit(): void {
    //StatisticByDay
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;

    //StatisticByDayBySubject
    this.dataSource_1.paginator = this.paginator_1;
    this.dataSource_1.sort = this.sort_1;

    //StatisticByDayByStudent
    this.dataSource_2.paginator = this.paginator_2;
    this.dataSource_2.sort = this.sort_2;

    this.GetDSLop();
    this.GetDSSubject();
  }

  GetDSLop(){
    let resp = this.service.GetDSLop();
    resp.subscribe(response =>{
      if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      this.DSLop = result.data;
    })
  }

  GetDSSubject(){
    let resp = this.service.GetListSubject();
    resp.subscribe(response =>{
      if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      console.log(result);
      this.DSSubject = result.data;
    })
  }

  GetMonthDay(value){
    if (value < 10){
      return "0" + String(value);
    }
    return value;
  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }

  applyFilter_1(filterValue: string) {
    this.dataSource_1.filter = filterValue.trim().toLowerCase();
  }

  applyFilter_2(filterValue: string) {
    this.dataSource_2.filter = filterValue.trim().toLowerCase();
  }

  public OutputToExcel(lop: string){
    let date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
    let resp = this.service.GV_GetFileExcelByMonth(date, lop);

    resp.subscribe(response => {
      if (response){
        let blob = new Blob([response], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});
        importedSaveAs(blob, lop + "-" + date + ".xlsx");
      }
    })
  }

  public GetDSStatisticByMonth(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByMonth(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource.data = result.data as StatisticByMonth[];
    });
  }

  public GetDSStatisticByMonthBySubject(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByMonthBySubject(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource_1.data = result.data as StatisticByMonthBySubject[];
    });
  }

  public GetDSStatisticByMonthByStudent(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByMonthByStudent(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource_2.data = result.data as StatisticByMonthByStudent[];
    });
  }

  public StartStatistic(lop: string) {
    this.GetDSStatisticByMonth(lop);
    this.GetDSStatisticByMonthByStudent(lop);
    this.GetDSStatisticByMonthBySubject(lop);
  }

}
