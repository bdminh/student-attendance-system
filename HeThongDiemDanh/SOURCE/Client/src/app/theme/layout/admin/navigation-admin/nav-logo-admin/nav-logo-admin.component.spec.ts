import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavLogoAdminComponent } from './nav-logo-admin.component';

describe('NavLogoAdminComponent', () => {
  let component: NavLogoAdminComponent;
  let fixture: ComponentFixture<NavLogoAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavLogoAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavLogoAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
