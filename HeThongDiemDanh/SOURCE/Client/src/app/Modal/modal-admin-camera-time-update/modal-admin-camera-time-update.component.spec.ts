import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { ModalAdminCameraTimeUpdateComponent } from './modal-admin-camera-time-update.component';

describe('ModalAdminCameraTimeUpdateComponent', () => {
  let component: ModalAdminCameraTimeUpdateComponent;
  let fixture: ComponentFixture<ModalAdminCameraTimeUpdateComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ ModalAdminCameraTimeUpdateComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(ModalAdminCameraTimeUpdateComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
