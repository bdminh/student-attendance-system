import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavGroupAdminComponent } from './nav-group-admin.component';

describe('NavGroupAdminComponent', () => {
  let component: NavGroupAdminComponent;
  let fixture: ComponentFixture<NavGroupAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavGroupAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavGroupAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
