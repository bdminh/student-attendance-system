import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvConfigurationComponent } from './hssv-configuration.component';

describe('HssvConfigurationComponent', () => {
  let component: HssvConfigurationComponent;
  let fixture: ComponentFixture<HssvConfigurationComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvConfigurationComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvConfigurationComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
