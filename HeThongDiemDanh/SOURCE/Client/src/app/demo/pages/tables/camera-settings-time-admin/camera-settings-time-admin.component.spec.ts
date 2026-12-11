import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { CameraSettingsTimeAdminComponent } from './camera-settings-time-admin.component';

describe('CameraSettingsTimeAdminComponent', () => {
  let component: CameraSettingsTimeAdminComponent;
  let fixture: ComponentFixture<CameraSettingsTimeAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ CameraSettingsTimeAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(CameraSettingsTimeAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
