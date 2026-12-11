import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { GvConfigurationComponent } from './gv-configuration.component';

describe('GvConfigurationComponent', () => {
  let component: GvConfigurationComponent;
  let fixture: ComponentFixture<GvConfigurationComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ GvConfigurationComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(GvConfigurationComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
