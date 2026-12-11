import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavRightComponent } from './gv-nav-right.component';

describe('GvNavRightComponent', () => {
  let component: GvNavRightComponent;
  let fixture: ComponentFixture<GvNavRightComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavRightComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavRightComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
