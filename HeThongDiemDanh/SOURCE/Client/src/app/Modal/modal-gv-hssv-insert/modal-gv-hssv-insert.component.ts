import { Component, Inject , Input, OnInit, TemplateRef, ViewChild } from '@angular/core';
import { NgbModal, NgbModalRef } from '@ng-bootstrap/ng-bootstrap';
import { MatDialogRef, MAT_DIALOG_DATA } from '@angular/material/dialog';

@Component({
  selector: 'app-modal-gv-hssv-insert',
  templateUrl: './modal-gv-hssv-insert.component.html',
  styleUrls: ['./modal-gv-hssv-insert.component.scss']
})
export class ModalGVHSSVInsertComponent implements OnInit {

  ngOnInit(){ }

  constructor(
    public dialogRef: MatDialogRef<ModalGVHSSVInsertComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any) { }

  onNoClick(): void {
    this.dialogRef.close({ });
  }
}
