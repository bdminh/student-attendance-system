import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvComponent } from './hssv.component';

describe('HssvComponent', () => {
  let component: HssvComponent;
  let fixture: ComponentFixture<HssvComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
