import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavContentComponent } from './gv-nav-content.component';

describe('GvNavContentComponent', () => {
  let component: GvNavContentComponent;
  let fixture: ComponentFixture<GvNavContentComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavContentComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavContentComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
