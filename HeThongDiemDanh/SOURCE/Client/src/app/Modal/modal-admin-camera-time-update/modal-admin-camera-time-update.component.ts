import { Component, Inject , Input, OnInit, TemplateRef, ViewChild } from '@angular/core';
import { NgbModal, NgbModalRef } from '@ng-bootstrap/ng-bootstrap';
import { MatDialogRef, MAT_DIALOG_DATA } from '@angular/material/dialog';

@Component({
  selector: 'app-modal-admin-camera-time-update',
  templateUrl: './modal-admin-camera-time-update.component.html',
  styleUrls: ['./modal-admin-camera-time-update.component.scss']
})
export class ModalAdminCameraTimeUpdateComponent implements OnInit {

  constructor(public dialogRef: MatDialogRef<ModalAdminCameraTimeUpdateComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any) { }

  ngOnInit(){
  }

  onNoClick(): void {
    this.dialogRef.close({ });
  }
}
