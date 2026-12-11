import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavBarComponent } from './hssv-nav-bar.component';

describe('HssvNavBarComponent', () => {
  let component: HssvNavBarComponent;
  let fixture: ComponentFixture<HssvNavBarComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavBarComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavBarComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
