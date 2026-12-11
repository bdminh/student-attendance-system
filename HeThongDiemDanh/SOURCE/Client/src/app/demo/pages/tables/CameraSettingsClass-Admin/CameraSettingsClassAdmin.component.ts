import { Component, OnInit, ViewChild } from "@angular/core";
import { Admin_CameraClassService } from "../../../../services/Admin_CameraClass.service";
import { DSCamera } from "../../../../DataSource/Admin_CameraClass";
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { CheckAuthentication } from "../../../../services/Auth.service";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";
import { ModalCameraSettingsClassAdminComponent } from "../../../../Modal/camera-settings-class-admin/camera-settings-class-admin.component";
import { DeleteCameraSettingsClassModalComponent } from "../../../../Modal/delete-camera-settings-class-modal/delete-camera-settings-class-modal.component";

@Component({
  selector: "app-camerasettingsclasss-admin",
  templateUrl: "./CameraSettingsClassAdmin.component.html",
  styleUrls: ["./CameraSettingsClassAdmin.component.scss"],
})
export class CameraSettingsClassAdminComponent implements OnInit {
  //dùng để get
  ELEMENT_DATA: DSCamera[]; //class
  displayedColumns: string[] = [
    "idcamera",
    "ip",
    "username",
    "password",
    "room",
    "status",
    "btnOpen",
    "btnTest",
    "btnUpdate",
    "btnDelete",
  ];
  dataSource = new MatTableDataSource<DSCamera>(this.ELEMENT_DATA);
  imageDefault: any;
  server = "http://localhost:5000";

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  constructor(
    private service: Admin_CameraClassService,
    public dialog: MatDialog,
    private checkAuthentication: CheckAuthentication
  ) {}

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
    this.GetDSCamera();
  }

  public GetDSCamera() {
    let resp = this.service.GetDSCamera();
    console.log(resp);
    resp.subscribe((report) => {
      //if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource.data = result.data as DSCamera[];
    });
  }

  public CheckConnection(
    id: number,
    username: string,
    password: string,
    ip: string
  ): void {
    let resp = this.service.CheckCamera(id, username, password, ip);
    console.log(resp);
    resp.subscribe((report) => {
      //if (this.checkAuthentication.check(report)) { return; }
      this.GetDSCamera();
    });

  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }

  OpenCamera(idcamera, username, password, ip): void {
    this.imageDefault = "http://localhost:5000/api/video_feed?" + 'idcamera=' + idcamera +'&username=' + username + '&password=' + password + '&ip=' + ip;;
  }

  openDialogInsert(): void {
    const dialogRef = this.dialog.open(ModalCameraSettingsClassAdminComponent, {
      width: "250px",
      data: {
        id: "",
        ip: "",
        username: "",
        password: "",
        room: "",
        title: "Thêm Camera",
      }, //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result != false) {
        console.log("The dialog was closed", result);
        this.service
          .AddCamera(result.ip, result.room, result.username, result.password)
          .subscribe((response) => {
            //if (this.checkAuthentication.check(response)) { return; }
            var result = JSON.parse(response);
            alert(result.message);
            this.GetDSCamera();
          });
      }
    });
  }

  openDialogUpdate(
    id: string,
    ip: string,
    username: string,
    password: string,
    room: string
  ): void {
    const dialogRef = this.dialog.open(ModalCameraSettingsClassAdminComponent, {
      width: "250px",
      data: {
        id: id,
        ip: ip,
        username: username,
        password: password,
        room: room,
        title: "Cập nhập Camera",
      }, //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result != false) {
        console.log("The dialog was closed", result);
        this.service
          .UpdateCamera(
            result.id,
            result.ip,
            result.username,
            result.password,
            result.room
          )
          .subscribe((response) => {
            //if (this.checkAuthentication.check(response)) { return; }
            var result = JSON.parse(response);
            alert(result.message);
            this.GetDSCamera();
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
          message: "Bạn có chắc muốn xóa camera này",
          Title: "Xóa Camera",
        }, //init ngModel cho dialog và form ở component này
      }
    );

    dialogRef.afterClosed().subscribe((result) => {
      console.log("The dialog was closed", result);
      if (result == true) {
        this.service.DeleteCamera(id).subscribe((response) => {
          //if (this.checkAuthentication.check(response)) { return; }
          var result = JSON.parse(response);
          alert(result.message);
          this.GetDSCamera();
        });
      }
    });
  }
}
