import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { ModalGvHssvDeleteComponent } from './modal-gv-hssv-delete.component';

describe('ModalGvHssvDeleteComponent', () => {
  let component: ModalGvHssvDeleteComponent;
  let fixture: ComponentFixture<ModalGvHssvDeleteComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ ModalGvHssvDeleteComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(ModalGvHssvDeleteComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
