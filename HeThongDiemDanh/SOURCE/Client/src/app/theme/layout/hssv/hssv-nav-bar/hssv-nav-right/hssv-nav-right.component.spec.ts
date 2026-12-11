import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavRightComponent } from './hssv-nav-right.component';

describe('HssvNavRightComponent', () => {
  let component: HssvNavRightComponent;
  let fixture: ComponentFixture<HssvNavRightComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavRightComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavRightComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
