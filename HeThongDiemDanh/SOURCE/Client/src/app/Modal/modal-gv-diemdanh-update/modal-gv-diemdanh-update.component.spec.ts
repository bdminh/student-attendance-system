import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { ModalGvDiemdanhUpdateComponent } from './modal-gv-diemdanh-update.component';

describe('ModalGvDiemdanhUpdateComponent', () => {
  let component: ModalGvDiemdanhUpdateComponent;
  let fixture: ComponentFixture<ModalGvDiemdanhUpdateComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ ModalGvDiemdanhUpdateComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(ModalGvDiemdanhUpdateComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
