import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavLogoComponent } from './gv-nav-logo.component';

describe('GvNavLogoComponent', () => {
  let component: GvNavLogoComponent;
  let fixture: ComponentFixture<GvNavLogoComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavLogoComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavLogoComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
