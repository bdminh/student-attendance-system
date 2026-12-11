import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { NavSearchAdminComponent } from './nav-search-admin.component';

describe('NavSearchAdminComponent', () => {
  let component: NavSearchAdminComponent;
  let fixture: ComponentFixture<NavSearchAdminComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ NavSearchAdminComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(NavSearchAdminComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
