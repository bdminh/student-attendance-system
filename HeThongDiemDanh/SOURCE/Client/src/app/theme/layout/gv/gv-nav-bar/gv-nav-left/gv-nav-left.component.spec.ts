import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavLeftComponent } from './gv-nav-left.component';

describe('GvNavLeftComponent', () => {
  let component: GvNavLeftComponent;
  let fixture: ComponentFixture<GvNavLeftComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavLeftComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavLeftComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
