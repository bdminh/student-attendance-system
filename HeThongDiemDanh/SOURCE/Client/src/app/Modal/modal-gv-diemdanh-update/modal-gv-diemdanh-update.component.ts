import { Component, Inject , Input, OnInit, TemplateRef, ViewChild } from '@angular/core';
import { NgbModal, NgbModalRef } from '@ng-bootstrap/ng-bootstrap';
import { MatDialogRef, MAT_DIALOG_DATA } from '@angular/material/dialog';

@Component({
  selector: 'app-modal-gv-diemdanh-update',
  templateUrl: './modal-gv-diemdanh-update.component.html',
  styleUrls: ['./modal-gv-diemdanh-update.component.scss']
})
export class ModalGvDiemdanhUpdateComponent implements OnInit {

  ngOnInit(){ }

  constructor(
    public dialogRef: MatDialogRef<ModalGvDiemdanhUpdateComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any) { }

  onNoClick(): void {
    this.dialogRef.close({ });
  }

}
