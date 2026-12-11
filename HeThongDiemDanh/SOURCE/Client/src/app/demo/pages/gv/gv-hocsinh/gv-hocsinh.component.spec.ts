import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvHocsinhComponent } from './gv-hocsinh.component';

describe('GvHocsinhComponent', () => {
  let component: GvHocsinhComponent;
  let fixture: ComponentFixture<GvHocsinhComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvHocsinhComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvHocsinhComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
