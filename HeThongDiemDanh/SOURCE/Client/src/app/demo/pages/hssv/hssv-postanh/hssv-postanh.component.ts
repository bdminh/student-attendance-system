import { Component, OnInit, ViewChild, ElementRef } from '@angular/core';
import { HSSV_PostAnhService } from '../../../../services/HSSV_UploadImage.service';
import { DSHinhAnh } from '../../../../DataSource/HSSV_PostAnh';
import { MatTableDataSource } from "@angular/material/table";
import { MatPaginator } from "@angular/material/paginator";
import { MatSort } from "@angular/material/sort";
import { MatDialog } from "@angular/material/dialog";
import { DeleteCameraSettingsClassModalComponent } from '../../../../Modal/delete-camera-settings-class-modal/delete-camera-settings-class-modal.component';
import { CheckAuthentication } from '../../../../services/Auth.service';
import { DomSanitizer } from '@angular/platform-browser';

@Component({
  selector: 'app-hssv-postanh',
  templateUrl: './hssv-postanh.component.html',
  styleUrls: ['./hssv-postanh.component.scss']
})
export class HssvPostanhComponent implements OnInit {
  //dùng để get
  ELEMENT_DATA: DSHinhAnh[]; //class

  displayedColumns: string[] = [
    "id",
    "path",
    "datecreate",
    "BtnDelete"
  ];
  
  a: string;
  selectedFile: File = null;
  files = []
  dataSource = new MatTableDataSource<DSHinhAnh>(this.ELEMENT_DATA);

  @ViewChild(MatPaginator, { static: true }) paginator: MatPaginator;
  @ViewChild(MatSort, { static: true }) sort: MatSort;
  @ViewChild("fileUpload", {static: false}) fileUpload: ElementRef;

  constructor(
    private service: HSSV_PostAnhService,
    public dialog: MatDialog,
    private checkAuthentication: CheckAuthentication,
    public domSanitizer: DomSanitizer
  ) { }

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
    this.a = JSON.parse(localStorage.getItem('Username'))
    this.GetThongTinHinhAnh(this.a['Username']);
  }

  onFileSelected(event){
    this.selectedFile = <File>event.target.files[0];
  }

  public GetThongTinHinhAnh(username) {
    let resp = this.service.GetDanhSachHinhAnh(username);
    console.log(resp);
    resp.subscribe((report) => {
      var result = JSON.parse(report);
      console.log(result);
      this.dataSource.data = result.data as DSHinhAnh[];
    });
  }

  openDialogDelete(id: string){
    const dialogRef = this.dialog.open(DeleteCameraSettingsClassModalComponent, {
      width: '300px',
      data: { message: "Bạn có chắc muốn xóa hình này", Title: "Xóa Hình Ảnh" } //init ngModel cho dialog và form ở component này
    });

    dialogRef.afterClosed().subscribe(result => {
      console.log('The dialog was closed', result);
      if (result == true) {
        this.service.DeleteHinhAnh(id).subscribe(response => {
          //if (this.checkAuthentication.check(response)) { return; }
          var result = JSON.parse(response);
          alert(result.data);
          this.GetThongTinHinhAnh(this.a['Username']);
        });
      }
    });
  }

  applyFilter(filterValue: string) {
    this.dataSource.filter = filterValue.trim().toLowerCase();
  }

  sendFile(file) {
    const formData = new FormData();
    formData.append('files[]', file.data);
    formData.append('username', this.a['Username']);
    file.inProgress = true;
    this.service.PostAnh(formData).subscribe((event: any) => {
        console.log(event);
        //if (this.checkAuthentication.check(event)) { return; }
        //var result = JSON.parse(event);
        this.GetThongTinHinhAnh(this.a['Username']);
    });
  }

  private sendFiles() {
    this.fileUpload.nativeElement.value = '';
    this.files.forEach(file => {
      this.sendFile(file);
    });
    //this.sendFile(this.files);
  }

  onClick() {
    const fileUpload = this.fileUpload.nativeElement; fileUpload.onchange = () => {
    for (let index = 0; index < fileUpload.files.length; index++)
    {
     const file = fileUpload.files[index];
     this.files.push({ data: file, inProgress: false, progress: 0});
    }
      this.sendFiles();      
      this.files = [];
    };
    fileUpload.click();    
  }

}
