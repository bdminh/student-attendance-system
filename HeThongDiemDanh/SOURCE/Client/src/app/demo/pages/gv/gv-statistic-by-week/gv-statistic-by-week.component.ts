import { Component, OnInit, ViewChild } from "@angular/core";
import { GV_StatisticByWeekService } from "../../../../services/GV_StatisticByWeek.service";
import { StatisticByWeek, StatisticByWeekByStudent, StatisticByWeekBySubject } from "../../../../DataSource/GV_StatisticByWeek";
import { ListSubject, DSLop } from "../../../../DataSource/GV_StatisticByWeek";
import { CheckAuthentication } from '../../../../services/Auth.service';
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";
import { saveAs as importedSaveAs} from "file-saver";

@Component({
  selector: 'app-gv-statistic-by-week',
  templateUrl: './gv-statistic-by-week.component.html',
  styleUrls: ['./gv-statistic-by-week.component.scss']
})
export class GvStatisticByWeekComponent implements OnInit {

  DSSubject: ListSubject[]
  DSLop: DSLop[]
  selected: { malop: string }
  date = new Date();

  //dùng để get StatisticByDay
  ELEMENT_DATA: StatisticByWeek[]; //class
  displayedColumns: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "date",
    "time",
    "subject",
    "status",
    "nhanxet"
  ];

  dataSource = new MatTableDataSource<StatisticByWeek>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  //dùng để get StatisticByWeekBySubject
  ELEMENT_DATA_1: StatisticByWeekBySubject[]; //class
  displayedColumns_1: string[] = [
    "date",
    "time",
    "subject",
    "slc",
    "slv"
  ];

  dataSource_1 = new MatTableDataSource<StatisticByWeekBySubject>(this.ELEMENT_DATA_1);

   @ViewChild('MatPaginator_1', { static: true }) paginator_1: MatPaginator;
   @ViewChild('MatSort_1', { static: true }) sort_1: MatSort;

  //dùng để get StatisticByWeekByStudent
  ELEMENT_DATA_2: StatisticByWeekByStudent[]; //class
  displayedColumns_2: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "subject",
    "slc",
    "slv"
  ];

  dataSource_2 = new MatTableDataSource<StatisticByWeekByStudent>(this.ELEMENT_DATA_2);

  @ViewChild('MatPaginator_2', { static: true }) paginator_2: MatPaginator;
  @ViewChild('MatSort_2', { static: true }) sort_2: MatSort;

  constructor(
    private service: GV_StatisticByWeekService,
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

  GetWeekDay(value){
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
    let date = this.date.getUTCFullYear() + "-" + this.GetWeekDay(this.date.getMonth() + 1) + "-" + this.GetWeekDay(this.date.getDate()) 
    let resp = this.service.GV_GetFileExcelByWeek(date, lop);

    resp.subscribe(response => {
      if (response){
        let blob = new Blob([response], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});
        importedSaveAs(blob, lop + "-" + date + ".xlsx");
      }
    })
  }

  public GetDSStatisticByWeek(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetWeekDay(this.date.getMonth() + 1) + "-" + this.GetWeekDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByWeek(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      console.log(result);
      this.dataSource.data = result.data as StatisticByWeek[];
    });
  }

  public GetDSStatisticByWeekBySubject(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetWeekDay(this.date.getMonth() + 1) + "-" + this.GetWeekDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByWeekBySubject(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      console.log(result);
      this.dataSource_1.data = result.data as StatisticByWeekBySubject[];
    });
  }

  public GetDSStatisticByWeekByStudent(lop: string) {
    let date = this.date.getUTCFullYear() + "-" + this.GetWeekDay(this.date.getMonth() + 1) + "-" + this.GetWeekDay(this.date.getDate()) 
    let resp = this.service.GV_StatisticByWeekByStudent(date, lop);

    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      console.log(result);
      this.dataSource_2.data = result.data as StatisticByWeekByStudent[];
    });
  }

  public StartStatistic(lop: string) {
    this.GetDSStatisticByWeek(lop);
    this.GetDSStatisticByWeekByStudent(lop);
    this.GetDSStatisticByWeekBySubject(lop);
  }

}
