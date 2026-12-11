import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvStatisticByMonthComponent } from './gv-statistic-by-month.component';

describe('GvStatisticByMonthComponent', () => {
  let component: GvStatisticByMonthComponent;
  let fixture: ComponentFixture<GvStatisticByMonthComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvStatisticByMonthComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvStatisticByMonthComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
