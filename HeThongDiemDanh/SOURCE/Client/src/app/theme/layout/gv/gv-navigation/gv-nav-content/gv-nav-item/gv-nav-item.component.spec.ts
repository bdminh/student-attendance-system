import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavItemComponent } from './gv-nav-item.component';

describe('GvNavItemComponent', () => {
  let component: GvNavItemComponent;
  let fixture: ComponentFixture<GvNavItemComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavItemComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavItemComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
