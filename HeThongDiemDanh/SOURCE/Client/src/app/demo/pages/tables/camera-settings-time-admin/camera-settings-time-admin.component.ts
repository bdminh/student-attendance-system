import { Component, OnInit, ViewChild } from "@angular/core";
import { Admin_TimeClassService } from "../../../../services/Admin_CameraTime.service";
import {
  DSGLV,
  DSLop,
  DSIDCamera,
  ListSubject,
  ListTimeSubject,
} from "../../../../DataSource/Admin_CameraTime";
import { CheckAuthentication } from "../../../../services/Auth.service";
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";
import { ModalAdminCameraTimeComponent } from "../../../../Modal/modal-admin-camera-time/modal-admin-camera-time.component";
import { ModalAdminCameraTimeUpdateComponent } from "../../../../Modal/modal-admin-camera-time-update/modal-admin-camera-time-update.component";
import { DeleteCameraSettingsClassModalComponent } from "../../../../Modal/delete-camera-settings-class-modal/delete-camera-settings-class-modal.component";

@Component({
  selector: "app-camera-settings-time-admin",
  templateUrl: "./camera-settings-time-admin.component.html",
  styleUrls: ["./camera-settings-time-admin.component.scss"],
})
export class CameraSettingsTimeAdminComponent implements OnInit {
  //dùng để get
  ELEMENT_DATA: DSGLV[]; //class
  displayedColumns: string[] = [
    "idtimework",
    "idcamera",
    "time",
    "date",
    "malop",
    "room",
    "subject",
    "btnUpdate",
    "btnDelete",
  ];

  ListSubject: ListSubject[];
  DSLop: DSLop[];
  DSIDCamera: DSIDCamera[];
  ListTimeSubject: ListTimeSubject[];

  selected: { malop: string };
  selected_IDCamera: { idcamera: string };
  selectedSubjectFrom: { idsubject: number };
  selectedSubjectTo: { idsubject: number };
  selected_MonHoc: { idtimesubject: number };

  date = new Date();
  time = new Date();

  dataSource = new MatTableDataSource<DSGLV>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  constructor(
    private service: Admin_TimeClassService,
    private checkAuthentication: CheckAuthentication,
    public dialog: MatDialog
  ) {}

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
    this.GetDSGioLamViec();
    this.GetDSLop();
    this.GetDSIDCamera();
    this.GetDSSubject();
    this.GetListTimeSubject();
  }

  GetDSSubject() {
    let resp = this.service.GetListSubject();
    resp.subscribe((response) => {
      var result = JSON.parse(response);
      console.log(result);
      this.ListSubject = result.data;
    });
  }

  GetListTimeSubject() {
    let resp = this.service.GetListTimeSubject();
    resp.subscribe((response) => {
      var result = JSON.parse(response);
      console.log(result);
      this.ListTimeSubject = result.data;
    });
  }

  GetDSIDCamera() {
    let resp = this.service.GetListidcamera();
    resp.subscribe((response) => {
      //if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      console.log(result.data["idcamera"]);
      this.DSIDCamera = result.data;
    });
  }

  GetDSLop() {
    let resp = this.service.GetDSLop();
    resp.subscribe((response) => {
      //if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      console.log(result.data["malop"]);
      this.DSLop = result.data;
    });
  }

  public GetDSGioLamViec() {
    let resp = this.service.GetDStimework();
    console.log(resp);
    resp.subscribe((report) => {
      //if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource.data = result.data as DSGLV[];
    });
  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }

  GetMonthDay(value) {
    if (value < 10) {
      return "0" + String(value);
    }
    return value;
  }

  openDialogInsert(): void {
    const dialogRef = this.dialog.open(ModalAdminCameraTimeComponent, {
      width: "300px",
      data: {
        idcamera: "",
        date: "",
        idtimefrom: "",
        idtimeto: "",
        listtimesubject: this.ListTimeSubject,
        malop: "",
        DSLop: this.DSLop,
        DSIDCamera: this.DSIDCamera,
        title: "Thêm giờ làm việc",
      }, //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result != false) {
        console.log(
          "The dialog was closed",
          result.idcamera,
          result.malop,
          result.date
        );
        
        let date;
        if (result.date.length == 10) {   
          date = result.date
        }
        else {
          this.date = result.date;
          date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
        }
        
         this.service
          .Addtimework(
            result.idcamera["idcamera"],
            date,
            result.idtimefrom["idtimesubject"],
            result.idtimeto["idtimesubject"],
            result.malop["malop"]
          )
          .subscribe((response) => {
            //if (this.checkAuthentication.check(response)) { return; }
            var result = JSON.parse(response);
            alert(result.message);
            this.GetDSGioLamViec();
          });
      }
    });
  }

  openDialogUpdate(
    idtimework: string,
    idcamera: string,
    date: string,
    malop: string
  ): void {
    const dialogRef = this.dialog.open(ModalAdminCameraTimeUpdateComponent, {
      width: "250px",
      data: {
        idtimework: idtimework,
        idcamera: idcamera,
        date: date,
        subject: "",
        listsubject: this.ListSubject,
        malop: malop,
        DSLop: this.DSLop,
        DSIDCamera: this.DSIDCamera,
        idtimesubject: "",
        listtimesubject: this.ListTimeSubject,
        title: "Cập nhập Giờ làm việc",
      }, //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result != false) {
        console.log("The dialog was closed", result);

        let date;
        if (result.date.length == 10) {   
          date = result.date
        }
        else {
          this.date = result.date;
          date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
        }

        this.service
          .Updatetimework(
            result.idtimework,
            result.idcamera["idcamera"],
            date,
            result.idtimesubject,
            result.malop["malop"],
            result.subject["idsubject"]
          )
          .subscribe((response) => {
            //if (this.checkAuthentication.check(response)) { return; }
            var result = JSON.parse(response);
            alert(result.message);
            this.GetDSGioLamViec();
          });
      }
    });
  }

  openDialogDelete(id: string) {
    const dialogRef = this.dialog.open(
      DeleteCameraSettingsClassModalComponent,
      {
        width: "300px",
        data: {
          message: "Bạn có chắc muốn xóa giờ làm việc này",
          Title: "Xóa giờ làm việc",
        }, //init ngModel cho dialog và form ở component này
      }
    );

    dialogRef.afterClosed().subscribe((result) => {
      console.log("The dialog was closed", result);
      if (result == true) {
        this.service.Deletetimework(id).subscribe((response) => {
          //if (this.checkAuthentication.check(response)) { return; }
          var result = JSON.parse(response);
          alert(result.message);
          this.GetDSGioLamViec();
        });
      }
    });
  }
}
