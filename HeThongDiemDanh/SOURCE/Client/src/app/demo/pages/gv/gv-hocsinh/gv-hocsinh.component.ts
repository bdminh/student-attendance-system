import { Component, OnInit, ViewChild } from "@angular/core";
import { GV_HocSinhService } from "../../../../services/GV_HocSinh.service";
import { DSHocSinh, DSLop } from "../../../../DataSource/GV_HocSinh";
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";
import { ModalGVHSSVInsertComponent } from './../../../../Modal/modal-gv-hssv-insert/modal-gv-hssv-insert.component';
import { ModalGvHssvUpdateComponent } from './../../../../Modal/modal-gv-hssv-update/modal-gv-hssv-update.component';
import { ModalGvHssvDeleteComponent } from './../../../../Modal/modal-gv-hssv-delete/modal-gv-hssv-delete.component';

@Component({
  selector: "app-gv-hocsinh",
  templateUrl: "./gv-hocsinh.component.html",
  styleUrls: ["./gv-hocsinh.component.scss"],
})
export class GvHocsinhComponent implements OnInit {
  //dùng để get
  ELEMENT_DATA: DSHocSinh[]; //class

  displayedColumns: string[] = [
    "idhssv",
    "malop",
    "maso",
    "lastname",
    "name",
    "dateofbirth",
    "phone",
    "email",
    "btnUpdate",
    "btnDelete"
  ];

  DSLop: DSLop[]
  selected: { malop: string}
  date = new Date();
  dataSource = new MatTableDataSource<DSHocSinh>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  constructor(private service: GV_HocSinhService, public dialog: MatDialog) {}

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
    this.GetDSLop();
  }

  GetDSLop(){
    let resp = this.service.GetDSLop();
    resp.subscribe(response =>{
      var result = JSON.parse(response);
      console.log(result.data["malop"]);
      this.DSLop = result.data;
    })
  }

  public GetThongTinHocSinh(malop) {
    let resp = this.service.GetDSHocSinh(malop);
    console.log(resp);
    resp.subscribe((report) => {
      var result = JSON.parse(report);
      this.dataSource.data = result.data as DSHocSinh[];
    });
  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }

  GetMonthDay(value){
    if (value < 10){
      return "0" + String(value);
    }
    return value;
  }

  openDialogInsert(): void {
    const dialogRef = this.dialog.open(ModalGVHSSVInsertComponent, {
      width: "300px",
      data: {
        malop: "",
        maso: "",
        lastname: "",
        name: "",
        dateofbirth: "",
        phone: "",
        email: "",
        title: "Thêm học sinh",
      }, //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result != false) {
        console.log(
          "The dialog was closed",
          result.malop,
          result.maso,
          result.lastname,
          result.name,
          result.dateofbirth,
          result.phone,
          result.email
        );

        let date;
        if (result.dateofbirth.length == 10) {   
          date = result.dateofbirth
        }
        else {
          this.date = result.dateofbirth;
          date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
        }
        
         this.service
          .InsertHocSinh(
            result.malop,
            result.maso,
            result.lastname,
            result.name,
            date,
            result.phone,
            result.email
          )
          .subscribe((response) => {
            //if (this.checkAuthentication.check(response)) { return; }
            var json = JSON.parse(response);
            alert(json.message);
            this.GetThongTinHocSinh(result.malop);
          });
      }
    });
  }

  openDialogUpdate(
    idhssv: string,
    malop: string,
    maso: string,
    lastname: string,
    name: string,
    dateofbirth: string,
    phone: string,
    email: string 
  ): void {
    const dialogRef = this.dialog.open(ModalGvHssvUpdateComponent, {
      width: "250px",
      data: {
        idhssv: idhssv,
        malop: malop,
        maso: maso,
        lastname: lastname,
        name: name,
        dateofbirth: dateofbirth,
        phone: phone,
        email: email,
        title: "Cập nhật thông tin học sinh",
      }, //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result != false) {
        console.log("The dialog was closed", result);

        let date;
        if (result.dateofbirth.length == 10) {   
          date = result.dateofbirth
        }
        else {
          this.date = result.dateofbirth;
          date = this.date.getUTCFullYear() + "-" + this.GetMonthDay(this.date.getMonth() + 1) + "-" + this.GetMonthDay(this.date.getDate()) 
        }

        this.service
          .UpdateHocSinh(
            result.idhssv,
            result.malop,
            result.maso,
            result.lastname,
            result.name,
            date,
            result.phone,
            result.email
          )
          .subscribe((response) => {
            //if (this.checkAuthentication.check(response)) { return; }
            var json = JSON.parse(response);
            alert(json.message);
            this.GetThongTinHocSinh(result.malop);
          });
      }
    });
  }

  openDialogDelete(id: string) {
    const dialogRef = this.dialog.open(
      ModalGvHssvDeleteComponent,
      {
        width: "300px",
        data: {
          message: "Bạn có chắc muốn xóa học sinh này",
          Title: "Xóa học sinh",
        }, //init ngModel cho dialog và form ở component này
      }
    );

    dialogRef.afterClosed().subscribe((result) => {
      console.log("The dialog was closed", result);
      if (result == true) {
        this.service.DeleteHocSinh(id).subscribe((response) => {
          //if (this.checkAuthentication.check(response)) { return; }
          var result = JSON.parse(response);
          alert(result.message);
          this.GetThongTinHocSinh(this.selected['malop']);
        });
      }
    });
  }
}
