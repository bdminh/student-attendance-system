import { Component, Inject, OnInit } from "@angular/core";
import { MatDialogRef, MAT_DIALOG_DATA } from "@angular/material/dialog";

@Component({
  selector: "app-modal-gv-hssv-delete",
  templateUrl: "./modal-gv-hssv-delete.component.html",
  styleUrls: ["./modal-gv-hssv-delete.component.scss"],
})
export class ModalGvHssvDeleteComponent implements OnInit {
  constructor(
    public dialogRef: MatDialogRef<ModalGvHssvDeleteComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any
  ) {}

  ngOnInit(): void {}
}
