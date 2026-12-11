import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavLeftComponent } from './hssv-nav-left.component';

describe('HssvNavLeftComponent', () => {
  let component: HssvNavLeftComponent;
  let fixture: ComponentFixture<HssvNavLeftComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavLeftComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavLeftComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
