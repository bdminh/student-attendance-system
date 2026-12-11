import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvNavigationComponent } from './hssv-navigation.component';

describe('HssvNavigationComponent', () => {
  let component: HssvNavigationComponent;
  let fixture: ComponentFixture<HssvNavigationComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvNavigationComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvNavigationComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
