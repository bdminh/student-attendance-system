import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavCollapseComponent } from './hssv-nav-collapse.component';

describe('HssvNavCollapseComponent', () => {
  let component: HssvNavCollapseComponent;
  let fixture: ComponentFixture<HssvNavCollapseComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavCollapseComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavCollapseComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
