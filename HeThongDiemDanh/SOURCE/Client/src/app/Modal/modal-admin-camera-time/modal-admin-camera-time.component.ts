import { Component, Inject , Input, OnInit, TemplateRef, ViewChild } from '@angular/core';
import { NgbModal, NgbModalRef } from '@ng-bootstrap/ng-bootstrap';
import { MatDialogRef, MAT_DIALOG_DATA } from '@angular/material/dialog';

@Component({
  selector: 'app-modal-admin-camera-time',
  templateUrl: './modal-admin-camera-time.component.html',
  styleUrls: ['./modal-admin-camera-time.component.scss']
})
export class ModalAdminCameraTimeComponent implements OnInit {

  ngOnInit(){ }

  constructor(public dialogRef: MatDialogRef<ModalAdminCameraTimeComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any) { }

    onNoClick(): void {
      this.dialogRef.close({ });
    }

}
