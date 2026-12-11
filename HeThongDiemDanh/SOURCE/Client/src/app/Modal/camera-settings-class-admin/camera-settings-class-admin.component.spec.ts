import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { Modal_CameraSettingsClassAdminComponent } from './camera-settings-class-admin.component';

describe('CameraSettingsClassAdminComponent', () => {
  let component: Modal_CameraSettingsClassAdminComponent;
  let fixture: ComponentFixture<Modal_CameraSettingsClassAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ Modal_CameraSettingsClassAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(Modal_CameraSettingsClassAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
