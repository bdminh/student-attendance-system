import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { TaiKhoanAdminComponent } from './tai-khoan-admin.component';

describe('TaiKhoanAdminComponent', () => {
  let component: TaiKhoanAdminComponent;
  let fixture: ComponentFixture<TaiKhoanAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ TaiKhoanAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(TaiKhoanAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
