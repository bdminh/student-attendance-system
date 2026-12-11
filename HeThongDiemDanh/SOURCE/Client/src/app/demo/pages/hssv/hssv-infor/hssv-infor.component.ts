import { Component, OnInit, ViewChild } from "@angular/core";
import { HSSV_InforService } from "../../../../services/HSSV_Infor.service";
import { DSHocSinh } from "../../../../DataSource/HSSV_Infor";
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { NgbModal, NgbModalRef } from "@ng-bootstrap/ng-bootstrap";

@Component({
  selector: "app-hssv-infor",
  templateUrl: "./hssv-infor.component.html",
  styleUrls: ["./hssv-infor.component.scss"],
})
export class HssvInforComponent implements OnInit {
  //dùng để get
  ELEMENT_DATA: DSHocSinh[]; //class
  displayedColumns: string[] = [
    "malop",
    "maso",
    "lastname",
    "name",
    "dateofbirth",
    "email",
    "phone"
  ];
  dataSource = new MatTableDataSource<DSHocSinh>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;

  constructor(
    private service: HSSV_InforService,
    public dialog: MatDialog
  ) {}

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
    var a = JSON.parse(localStorage.getItem('Username'))
    this.GetThongTinHocSinh(a['Username']);
  }

  public GetThongTinHocSinh(Username) {
    let resp = this.service.GetThongTinHocSinh(Username);
    console.log(resp);
    resp.subscribe((report) => {
      var result = JSON.parse(report);
      this.dataSource.data = result.data as DSHocSinh[];
    });
  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }
}
