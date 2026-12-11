import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavCollapseComponent } from './gv-nav-collapse.component';

describe('GvNavCollapseComponent', () => {
  let component: GvNavCollapseComponent;
  let fixture: ComponentFixture<GvNavCollapseComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavCollapseComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavCollapseComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
