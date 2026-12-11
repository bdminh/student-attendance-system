import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { DeleteCameraSettingsClassModalComponent } from './delete-camera-settings-class-modal.component';

describe('DeleteCameraSettingsClassModalComponent', () => {
  let component: DeleteCameraSettingsClassModalComponent;
  let fixture: ComponentFixture<DeleteCameraSettingsClassModalComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ DeleteCameraSettingsClassModalComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(DeleteCameraSettingsClassModalComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
