import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavCollapseAdminComponent } from './nav-collapse-admin.component';

describe('NavCollapseAdminComponent', () => {
  let component: NavCollapseAdminComponent;
  let fixture: ComponentFixture<NavCollapseAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavCollapseAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavCollapseAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
