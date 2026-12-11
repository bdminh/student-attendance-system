import { Component, OnInit, ViewChild } from "@angular/core";
import { GV_StatisticByDayService } from "../../../../services/GV_StatisticByDay.service";
import { StatisticByDay, StatisticByDayByStudent, StatisticByDayBySubject } from "../../../../DataSource/GV_StatisticByDay";
import { ListSubject, DSLop } from "../../../../DataSource/GV_StatisticByDay";
import { CheckAuthentication } from '../../../../services/Auth.service';
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";
import { saveAs as importedSaveAs} from "file-saver";

@Component({
  selector: 'app-gv-statistic-by-day',
  templateUrl: './gv-statistic-by-day.component.html',
  styleUrls: ['./gv-statistic-by-day.component.scss']
})
export class GvStatisticByDayComponent implements OnInit {

  DSSubject: ListSubject[]
  DSLop: DSLop[]
  selected: { malop: string }
  date = new Date();

  //dùng để get StatisticByDay
  ELEMENT_DATA: StatisticByDay[]; //class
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

  dataSource = new MatTableDataSource<StatisticByDay>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  //dùng để get StatisticByDayBySubject
  ELEMENT_DATA_1: StatisticByDayBySubject[]; //class
  displayedColumns_1: string[] = [
    "date",
    "time",
    "subject",
    "slc",
    "slv"
  ];

  dataSource_1 = new MatTableDataSource<StatisticByDayBySubject>(this.ELEMENT_DATA_1);

   @ViewChild('MatPaginator_1', { static: true }) paginator_1: MatPaginator;
   @ViewChild('MatSort_1', { static: true }) sort_1: MatSort;

  //dùng để get StatisticByDayByStudent
  ELEMENT_DATA_2: StatisticByDayByStudent[]; //class
  displayedColumns_2: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "subject",
    "slc",
    "slv"
  ];

  dataSource_2 = new MatTableDataSource<StatisticByDayByStudent>(this.ELEMENT_DATA_2);

  @ViewChild('MatPaginator_2', { static: true }) paginator_2: MatPaginator;
  @ViewChild('MatSort_2', { static: true }) sort_2: MatSort;

  constructor(
    private service: GV_StatisticByDayService,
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
    let resp = this.service.GV_GetFileExcelByDay(date, lop);

    resp.subscribe(response => {
      if (response){
        let blob = new Blob([response], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});
        importedSaveAs(blob, lop + "-" + date + ".xlsx");
      }
    })
  }

  public GetDSStatisticByDay(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByDay(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource.data = result.data as StatisticByDay[];
    });
  }

  public GetDSStatisticByDayBySubject(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByDayBySubject(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource_1.data = result.data as StatisticByDayBySubject[];
    });
  }

  public GetDSStatisticByDayByStudent(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByDayByStudent(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource_2.data = result.data as StatisticByDayByStudent[];
    });
  }

  public StartStatistic(lop: string) {
    this.GetDSStatisticByDay(lop);
    this.GetDSStatisticByDayByStudent(lop);
    this.GetDSStatisticByDayBySubject(lop);
  }

}
