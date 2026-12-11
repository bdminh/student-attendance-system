import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavSearchComponent } from './hssv-nav-search.component';

describe('HssvNavSearchComponent', () => {
  let component: HssvNavSearchComponent;
  let fixture: ComponentFixture<HssvNavSearchComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavSearchComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavSearchComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
