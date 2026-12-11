import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavSearchComponent } from './gv-nav-search.component';

describe('GvNavSearchComponent', () => {
  let component: GvNavSearchComponent;
  let fixture: ComponentFixture<GvNavSearchComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavSearchComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavSearchComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
