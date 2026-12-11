import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavItemAdminComponent } from './nav-item-admin.component';

describe('NavItemAdminComponent', () => {
  let component: NavItemAdminComponent;
  let fixture: ComponentFixture<NavItemAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavItemAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavItemAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
