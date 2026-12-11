import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvStatisticByWeekComponent } from './gv-statistic-by-week.component';

describe('GvStatisticByWeekComponent', () => {
  let component: GvStatisticByWeekComponent;
  let fixture: ComponentFixture<GvStatisticByWeekComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvStatisticByWeekComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvStatisticByWeekComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
