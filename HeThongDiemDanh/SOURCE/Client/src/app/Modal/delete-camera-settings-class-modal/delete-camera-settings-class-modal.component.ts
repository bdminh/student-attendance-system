import { Component, Inject, OnInit } from "@angular/core";
import { MatDialogRef, MAT_DIALOG_DATA } from "@angular/material/dialog";

@Component({
  selector: "app-delete-camera-settings-class-modal",
  templateUrl: "./delete-camera-settings-class-modal.component.html",
  styleUrls: ["./delete-camera-settings-class-modal.component.scss"],
})
export class DeleteCameraSettingsClassModalComponent implements OnInit {
  constructor(
    public dialogRef: MatDialogRef<DeleteCameraSettingsClassModalComponent>,
    @Inject(MAT_DIALOG_DATA) public data: any
  ) {}

  ngOnInit(): void {}
}
