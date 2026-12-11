import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvPostanhComponent } from './hssv-postanh.component';

describe('HssvPostanhComponent', () => {
  let component: HssvPostanhComponent;
  let fixture: ComponentFixture<HssvPostanhComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvPostanhComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvPostanhComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
