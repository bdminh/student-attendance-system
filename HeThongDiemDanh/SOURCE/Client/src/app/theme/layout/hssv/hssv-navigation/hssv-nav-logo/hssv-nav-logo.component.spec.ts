import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavLogoComponent } from './hssv-nav-logo.component';

describe('HssvNavLogoComponent', () => {
  let component: HssvNavLogoComponent;
  let fixture: ComponentFixture<HssvNavLogoComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavLogoComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavLogoComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
