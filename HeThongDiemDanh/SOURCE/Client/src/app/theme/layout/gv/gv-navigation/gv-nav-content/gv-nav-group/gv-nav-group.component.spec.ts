import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavGroupComponent } from './gv-nav-group.component';

describe('GvNavGroupComponent', () => {
  let component: GvNavGroupComponent;
  let fixture: ComponentFixture<GvNavGroupComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavGroupComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavGroupComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
