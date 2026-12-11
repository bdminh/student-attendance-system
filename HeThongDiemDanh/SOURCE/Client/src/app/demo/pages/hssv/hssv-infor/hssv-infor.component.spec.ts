import { async, ComponentFixture, TestBed } from '@angular/core/testing';

import { HssvInforComponent } from './hssv-infor.component';

describe('HssvInforComponent', () => {
  let component: HssvInforComponent;
  let fixture: ComponentFixture<HssvInforComponent>;

  beforeEach(async(() => {
    TestBed.configureTestingModule({
      declarations: [ HssvInforComponent ]
    })
    .compileComponents();
  }));

  beforeEach(() => {
    fixture = TestBed.createComponent(HssvInforComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
