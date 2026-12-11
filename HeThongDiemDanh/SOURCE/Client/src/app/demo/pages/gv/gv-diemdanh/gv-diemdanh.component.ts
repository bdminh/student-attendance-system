import { Component, OnInit, ViewChild } from "@angular/core";
import { GV_DiemDanhService } from "../../../../services/GV_DiemDanh.service";
import {
  DSDiemDanh,
  DSLop,
  ListTimeSubject,
} from "../../../../DataSource/GV_DiemDanh";
import { CheckAuthentication } from "../../../../services/Auth.service";
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";
import { ModalGvDiemdanhUpdateComponent } from "./../../../../Modal/modal-gv-diemdanh-update/modal-gv-diemdanh-update.component";

@Component({
  selector: "app-gv-diemdanh",
  templateUrl: "./gv-diemdanh.component.html",
  styleUrls: ["./gv-diemdanh.component.scss"],
})
export class GvDiemdanhComponent implements OnInit {
  //dùng để get
  ELEMENT_DATA: DSDiemDanh[]; //class
  displayedColumns: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "status",
    "gv",
    "nhanxet",
    "image0",
    "image1",
    "BtnUpdate",
  ];

  DSSubject: ListTimeSubject[];
  DSLop: DSLop[];
  selected: { malop: string };
  selected_Subject: { idtimesubject: string };
  json: string;
  date = new Date();
  time = new Date();

  dataSource = new MatTableDataSource<DSDiemDanh>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  constructor(
    private service: GV_DiemDanhService,
    private checkAuthentication: CheckAuthentication,
    public dialog: MatDialog
  ) {}

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
    this.GetDSLop();
    this.json = JSON.parse(localStorage.getItem("Username"));
    this.GetListTimeSubject();
  }

  GetListTimeSubject() {
    let resp = this.service.GetListTimeSubject();
    resp.subscribe((response) => {
      //if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      console.log(result);
      this.DSSubject = result.data;
    });
  }

  GetDSLop() {
    let resp = this.service.GetDSLop();
    resp.subscribe((response) => {
      //if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      this.DSLop = result.data;
    });
  }

  GetMonthDay(value) {
    if (value < 10) {
      return "0" + String(value);
    }
    return value;
  }

  public GetDSGioLamViec(malop: string, idtimesubject: string) {
    let date =
      this.date.getUTCFullYear() +
      "-" +
      this.GetMonthDay(this.date.getMonth() + 1) +
      "-" +
      this.GetMonthDay(this.date.getDate());

    let resp = this.service.GetDSDiemDanh(
      malop,
      date,
      idtimesubject,
      this.json["Username"]
    );

    console.log(localStorage.getItem("Username"));

    resp.subscribe((report) => {
      //if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      alert(result.message);
      console.log(result);
      this.dataSource.data = result.data as DSDiemDanh[];
    });
  }

  UpdateStatus(
    malop: string,
    maso: string,
    lastname: string,
    name: string,
    status: string,
    gv: string,
    nhanxet: string
  ): void {
    const dialogRef = this.dialog.open(ModalGvDiemdanhUpdateComponent, {
      width: "250px",
      data: {
        malop: malop,
        maso: maso,
        lastname: lastname,
        name: name,
        status: status,
        gv: gv,
        nhanxet: nhanxet,
        title: "Cập nhật thông tin học sinh",
      }, //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result != false) {
        console.log("The dialog was closed", result);

        let date =
          this.date.getUTCFullYear() +
          "-" +
          this.GetMonthDay(this.date.getMonth() + 1) +
          "-" +
          this.GetMonthDay(this.date.getDate());

        this.service
          .UpdateRecord(result.malop, result.maso, date, this.selected_Subject.idtimesubject, result.status, result.nhanxet)
          .subscribe((response) => {
            //if (this.checkAuthentication.check(response)) { return; }
            var json = JSON.parse(response);
            alert(json.message);
            this.GetDSGioLamViec(
              result.malop,
              this.selected_Subject.idtimesubject
            );
          });
      }
    });
  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }
}
