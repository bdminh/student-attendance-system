import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavContentAdminComponent } from './nav-content-admin.component';

describe('NavContentAdminComponent', () => {
  let component: NavContentAdminComponent;
  let fixture: ComponentFixture<NavContentAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavContentAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavContentAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
