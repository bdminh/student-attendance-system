import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvDiemdanhComponent } from './gv-diemdanh.component';

describe('GvDiemdanhComponent', () => {
  let component: GvDiemdanhComponent;
  let fixture: ComponentFixture<GvDiemdanhComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvDiemdanhComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvDiemdanhComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
