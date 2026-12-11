import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { ModalAdminTaikhoanComponent } from './modal-admin-taikhoan.component';

describe('ModalAdminTaikhoanComponent', () => {
  let component: ModalAdminTaikhoanComponent;
  let fixture: ComponentFixture<ModalAdminTaikhoanComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ ModalAdminTaikhoanComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(ModalAdminTaikhoanComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
