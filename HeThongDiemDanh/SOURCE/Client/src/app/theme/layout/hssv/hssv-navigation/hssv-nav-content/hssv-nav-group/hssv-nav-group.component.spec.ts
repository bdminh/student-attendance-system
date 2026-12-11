import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavGroupComponent } from './hssv-nav-group.component';

describe('HssvNavGroupComponent', () => {
  let component: HssvNavGroupComponent;
  let fixture: ComponentFixture<HssvNavGroupComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavGroupComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavGroupComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
