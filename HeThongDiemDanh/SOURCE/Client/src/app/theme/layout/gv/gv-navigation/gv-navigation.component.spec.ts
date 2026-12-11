import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvNavigationComponent } from './gv-navigation.component';

describe('GvNavigationComponent', () => {
  let component: GvNavigationComponent;
  let fixture: ComponentFixture<GvNavigationComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvNavigationComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvNavigationComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
