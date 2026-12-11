import { Component, Inject , Input, OnInit, TemplateRef, ViewChild } from '@angular/core';
import { NgbModal, NgbModalRef } from '@ng-bootstrap/ng-bootstrap';
import { MatDialogRef, MAT_DIALOG_DATA } from '@angular/material/dialog';

@Component({
  selector: 'app-modal-gv-hssv-update',
  templateUrl: './modal-gv-hssv-update.component.html',
  styleUrls: ['./modal-gv-hssv-update.component.scss']
})
export class ModalGvHssvUpdateComponent implements OnInit {

  ngOnInit(){ }

  constructor(
    public dialogRef: MatDialogRef<ModalGvHssvUpdateComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any) { }

  onNoClick(): void {
    this.dialogRef.close({ });
  }

}
