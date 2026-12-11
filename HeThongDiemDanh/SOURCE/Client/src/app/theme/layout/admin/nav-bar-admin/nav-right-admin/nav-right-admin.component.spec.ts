import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavRightAdminComponent } from './nav-right-admin.component';

describe('NavRightAdminComponent', () => {
  let component: NavRightAdminComponent;
  let fixture: ComponentFixture<NavRightAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavRightAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavRightAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
