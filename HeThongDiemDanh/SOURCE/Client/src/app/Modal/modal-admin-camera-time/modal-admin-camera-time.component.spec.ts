import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { ModalAdminCameraTimeComponent } from './modal-admin-camera-time.component';

describe('ModalAdminCameraTimeComponent', () => {
  let component: ModalAdminCameraTimeComponent;
  let fixture: ComponentFixture<ModalAdminCameraTimeComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ ModalAdminCameraTimeComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(ModalAdminCameraTimeComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
