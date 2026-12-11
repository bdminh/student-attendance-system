import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvStatisticByDayComponent } from './gv-statistic-by-day.component';

describe('GvStatisticByDayComponent', () => {
  let component: GvStatisticByDayComponent;
  let fixture: ComponentFixture<GvStatisticByDayComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvStatisticByDayComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvStatisticByDayComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
