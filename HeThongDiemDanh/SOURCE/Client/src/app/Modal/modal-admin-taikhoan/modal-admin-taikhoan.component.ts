import { Component, Inject , Input, OnInit, TemplateRef, ViewChild } from '@angular/core';
import { NgbModal, NgbModalRef } from '@ng-bootstrap/ng-bootstrap';
import { MatDialogRef, MAT_DIALOG_DATA } from '@angular/material/dialog';

@Component({
  selector: 'app-modal-admin-taikhoan',
  templateUrl: './modal-admin-taikhoan.component.html',
  styleUrls: ['./modal-admin-taikhoan.component.scss']
})
export class ModalAdminTaikhoanComponent implements OnInit {

  constructor(public dialogRef: MatDialogRef<ModalAdminTaikhoanComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any) { }

  ngOnInit(): void{
  }

  onNoClick(): void {
    this.dialogRef.close({ });
  }
}
