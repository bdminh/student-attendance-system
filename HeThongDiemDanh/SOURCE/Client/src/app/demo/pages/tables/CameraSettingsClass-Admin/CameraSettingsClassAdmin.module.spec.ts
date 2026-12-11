import { CameraSettingsClassAdminModule } from './CameraSettingsClassAdmin.module';

describe('CameraSettingsClassAdminModule', () => {
  let cameraSettingsclass: CameraSettingsClassAdminModule;

  beforeEach(() => {
    cameraSettingsclass = new CameraSettingsClassAdminModule();
  });

  it('should create an instance', () => {
    expect(cameraSettingsclass).toBeTruthy();
  });
});
