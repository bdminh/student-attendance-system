import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavLeftAdminComponent } from './nav-left-admin.component';

describe('NavLeftAdminComponent', () => {
  let component: NavLeftAdminComponent;
  let fixture: ComponentFixture<NavLeftAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavLeftAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavLeftAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
