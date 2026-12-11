import { Component, OnInit, ViewChild } from "@angular/core";
import { Admin_TaiKhoanService } from "../../../../services/Admin_TaiKhoan.service";
import { DSTaiKhoan } from "../../../../DataSource/Admin_TaiKhoan";
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { CheckAuthentication } from '../../../../services/Auth.service';
import { MatDialog } from "@angular/material/dialog";
import { ModalAdminTaikhoanComponent } from '../../../../Modal/modal-admin-taikhoan/modal-admin-taikhoan.component';

interface DSLop {
  malop?: string
}

@Component({
  selector: "app-tai-khoan-admin",
  templateUrl: "./tai-khoan-admin.component.html",
  styleUrls: ["./tai-khoan-admin.component.scss"],
})
export class TaiKhoanAdminComponent implements OnInit {
  //dùng để get
  Lop: string = "10A1";
  ELEMENT_DATA: DSTaiKhoan[]; //class
  displayedColumns: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "status",
    "ButtonUpdate",
  ];

  DSLop: DSLop[]

  selected: DSLop = { malop: "" }

  dataSource = new MatTableDataSource<DSTaiKhoan>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  constructor(
    private service: Admin_TaiKhoanService,
    public dialog: MatDialog,
    private checkAuthentication: CheckAuthentication
  ) {}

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

  public GetDSHocSinh(malop) {
    let resp = this.service.GetDSHocSinh(malop);
    console.log(resp);
    resp.subscribe((report) => {
      if (this.checkAuthentication.check(report)) { return; }
      var result = JSON.parse(report);
      this.dataSource.data = result.data as DSTaiKhoan[];
    });
  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }

  CreateUser(malop, maso) {
    this.service.UpdateHocSinh(malop, maso).subscribe(response => {
      //if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      console.log(result)
      this.GetDSHocSinh(this.selected.malop);
    });    
  }

  openDialogUpdate1(MaLop: string, MaSo: string, TenDangNhap: string, MatKhau: string): void {
    // const dialogRef = this.dialog.open(ModalAdminTaikhoanComponent, {
    //   width: '350px',
    //   data: { MaLop: MaLop, MaSo: MaSo, TenDangNhap: TenDangNhap, MatKhau: MatKhau, Title: "Cập nhập tài khoản" } //init ngModel cho dialog và form ở component này
    // });

    // dialogRef.afterClosed().subscribe(result => {
    //   if (result != false)
    //   {
    //     console.log('The dialog was closed', result);
    //     this.service.UpdateHocSinh(result.MaLop, result.MaSo, result.TenDangNhap, result.MatKhau).subscribe(response => {
    //       if (this.checkAuthentication.check(response)) { return; }
    //       var result = JSON.parse(response);
    //       alert(result.message);
    //       this.GetDSHocSinh(this.selected.MaLop);
    //     });
    //   }
    // });
  }

  GeneraAccount(){
    this.service.GenerateAccount().subscribe(response => {
      if (this.checkAuthentication.check(response)) { return; }
      var result = JSON.parse(response);
      alert(result.message);
      this.GetDSHocSinh(this.selected.malop);
    });
  }
}
