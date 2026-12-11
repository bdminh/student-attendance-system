import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { ModalGVHSSVInsertComponent } from './modal-gv-hssv-insert.component';

describe('ModalGVHSSVInsertComponent', () => {
  let component: ModalGVHSSVInsertComponent;
  let fixture: ComponentFixture<ModalGVHSSVInsertComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ ModalGVHSSVInsertComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(ModalGVHSSVInsertComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
