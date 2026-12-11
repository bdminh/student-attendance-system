import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { CameraSettingsClassAdminComponent } from './CameraSettingsClassAdmin.component';

describe('CameraSettingsClassAdminComponent', () => {
  let component: CameraSettingsClassAdminComponent;
  let fixture: ComponentFixture<CameraSettingsClassAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ CameraSettingsClassAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(CameraSettingsClassAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
