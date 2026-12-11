import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavBarComponent } from './gv-nav-bar.component';

describe('GvNavBarComponent', () => {
  let component: GvNavBarComponent;
  let fixture: ComponentFixture<GvNavBarComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavBarComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavBarComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
