import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavItemComponent } from './hssv-nav-item.component';

describe('HssvNavItemComponent', () => {
  let component: HssvNavItemComponent;
  let fixture: ComponentFixture<HssvNavItemComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavItemComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavItemComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
