import { Component, Inject , Input, OnInit, TemplateRef, ViewChild } from '@angular/core';
import { NgbModal, NgbModalRef } from '@ng-bootstrap/ng-bootstrap';
import { MatDialogRef, MAT_DIALOG_DATA } from '@angular/material/dialog';

@Component({
  selector: 'Minh',
  templateUrl: './camera-settings-class-admin.component.html',
  styleUrls: ['./camera-settings-class-admin.component.scss']
})
export class ModalCameraSettingsClassAdminComponent implements OnInit {

  ngOnInit(){ }

  constructor(
    public dialogRef: MatDialogRef<ModalCameraSettingsClassAdminComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any) { }

  onNoClick(): void {
    this.dialogRef.close({ });
  }
}
