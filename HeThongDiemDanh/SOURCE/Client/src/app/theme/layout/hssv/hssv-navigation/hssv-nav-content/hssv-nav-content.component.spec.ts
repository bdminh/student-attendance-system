import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavContentComponent } from './hssv-nav-content.component';

describe('HssvNavContentComponent', () => {
  let component: HssvNavContentComponent;
  let fixture: ComponentFixture<HssvNavContentComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavContentComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavContentComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
