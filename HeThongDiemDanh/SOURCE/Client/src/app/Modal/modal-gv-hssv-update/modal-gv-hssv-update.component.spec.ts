import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { ModalGvHssvUpdateComponent } from './modal-gv-hssv-update.component';

describe('ModalGvHssvUpdateComponent', () => {
  let component: ModalGvHssvUpdateComponent;
  let fixture: ComponentFixture<ModalGvHssvUpdateComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ ModalGvHssvUpdateComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(ModalGvHssvUpdateComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
