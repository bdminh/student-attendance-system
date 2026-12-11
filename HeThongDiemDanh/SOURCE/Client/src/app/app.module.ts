import { BrowserModule } from "@angular/platform-browser";
import { BrowserAnimationsModule } from "@angular/platform-browser/animations";
import { NgModule } from "@angular/core";
import { MDBBootstrapModule } from "angular-bootstrap-md";
import { HttpClientModule } from "@angular/common/http";
import { AppRoutingModule } from "./app-routing.module";
import { SharedModule } from "./theme/shared/shared.module";


import { AppComponent } from "./app.component";
import { AdminComponent } from "./theme/layout/admin/admin.component";
import { AuthComponent } from "./theme/layout/auth/auth.component";
import { HssvComponent } from "./theme/layout/hssv/hssv.component";
import { GvComponent } from "./theme/layout/gv/gv.component";

import { ToggleFullScreenDirective } from "./theme/shared/full-screen/toggle-full-screen";
import {
  NgbButtonsModule,
  NgbDropdownModule,
  NgbTabsetModule,
  NgbTooltipModule,
} from "@ng-bootstrap/ng-bootstrap";

import { A11yModule } from "@angular/cdk/a11y";
import { ClipboardModule } from "@angular/cdk/clipboard";
import { DragDropModule } from "@angular/cdk/drag-drop";
import { PortalModule } from "@angular/cdk/portal";
import { ScrollingModule } from "@angular/cdk/scrolling";
import { CdkStepperModule } from "@angular/cdk/stepper";
import { CdkTableModule } from "@angular/cdk/table";
import { CdkTreeModule } from "@angular/cdk/tree";
import { MatAutocompleteModule } from "@angular/material/autocomplete";
import { MatBadgeModule } from "@angular/material/badge";
import { MatBottomSheetModule } from "@angular/material/bottom-sheet";
import { MatCardModule } from "@angular/material/card";
import { MatCheckboxModule } from "@angular/material/checkbox";
import { MatChipsModule } from "@angular/material/chips";
import { MatStepperModule } from "@angular/material/stepper";
import { MatDividerModule } from "@angular/material/divider";
import { MatExpansionModule } from "@angular/material/expansion";
import { MatGridListModule } from "@angular/material/grid-list";
import { MatIconModule } from "@angular/material/icon";
import { MatListModule } from "@angular/material/list";
import { MatMenuModule } from "@angular/material/menu";
import { MatPaginatorModule } from "@angular/material/paginator";
import { MatProgressBarModule } from "@angular/material/progress-bar";
import { MatProgressSpinnerModule } from "@angular/material/progress-spinner";
import { MatRadioModule } from "@angular/material/radio";
import { MatSelectModule } from "@angular/material/select";
import { MatSidenavModule } from "@angular/material/sidenav";
import { MatSliderModule } from "@angular/material/slider";
import { MatSlideToggleModule } from "@angular/material/slide-toggle";
import { MatSnackBarModule } from "@angular/material/snack-bar";
import { MatSortModule } from "@angular/material/sort";
import { MatTableModule } from "@angular/material/table";
import { MatTabsModule } from "@angular/material/tabs";
import { MatToolbarModule } from "@angular/material/toolbar";
import { MatTooltipModule } from "@angular/material/tooltip";
import { MatTreeModule } from "@angular/material/tree";

//admin
import { ConfigurationComponent } from "./theme/layout/admin/configuration/configuration.component";
import { NavBarAdminComponent } from "./theme/layout/admin/nav-bar-admin/nav-bar-admin.component";
import { NavLeftAdminComponent } from "./theme/layout/admin/nav-bar-admin/nav-left-admin/nav-left-admin.component";
import { NavRightAdminComponent } from "./theme/layout/admin/nav-bar-admin/nav-right-admin/nav-right-admin.component";
import { NavigationAdminComponent } from "./theme/layout/admin/navigation-admin/navigation-admin.component";
import { NavContentAdminComponent } from "./theme/layout/admin/navigation-admin/nav-content-admin/nav-content-admin.component";
import { NavLogoAdminComponent } from "./theme/layout/admin/navigation-admin/nav-logo-admin/nav-logo-admin.component";
import { NavCollapseAdminComponent } from "./theme/layout/admin/navigation-admin/nav-content-admin/nav-collapse-admin/nav-collapse-admin.component";
import { NavGroupAdminComponent } from "./theme/layout/admin/navigation-admin/nav-content-admin/nav-group-admin/nav-group-admin.component";
import { NavItemAdminComponent } from "./theme/layout/admin/navigation-admin/nav-content-admin/nav-item-admin/nav-item-admin.component";
import { NavigationAdminItem } from "./theme/layout/admin/navigation-admin/navigation-admin";
import { NavSearchAdminComponent } from "./theme/layout/admin/nav-bar-admin/nav-left-admin/nav-search-admin/nav-search-admin.component";

//gv
import { GvConfigurationComponent } from "./theme/layout/gv/gv-configuration/gv-configuration.component";
import { GvNavBarComponent } from "./theme/layout/gv/gv-nav-bar/gv-nav-bar.component";
import { GvNavLeftComponent } from "./theme/layout/gv/gv-nav-bar/gv-nav-left/gv-nav-left.component";
import { GvNavRightComponent } from "./theme/layout/gv/gv-nav-bar/gv-nav-right/gv-nav-right.component";
import { GvNavigationComponent } from "./theme/layout/gv/gv-navigation/gv-navigation.component";
import { GvNavContentComponent } from "./theme/layout/gv/gv-navigation/gv-nav-content/gv-nav-content.component";
import { GvNavLogoComponent } from "./theme/layout/gv/gv-navigation/gv-nav-logo/gv-nav-logo.component";
import { GvNavCollapseComponent } from "./theme/layout/gv/gv-navigation/gv-nav-content/gv-nav-collapse/gv-nav-collapse.component";
import { GvNavGroupComponent } from "./theme/layout/gv/gv-navigation/gv-nav-content/gv-nav-group/gv-nav-group.component";
import { GvNavItemComponent } from "./theme/layout/gv/gv-navigation/gv-nav-content/gv-nav-item/gv-nav-item.component";
import { NavigationGVItem } from "./theme/layout/gv/gv-navigation/navigation-gv";
import { GvNavSearchComponent } from "./theme/layout/gv/gv-nav-bar/gv-nav-left/gv-nav-search/gv-nav-search.component";

//hssv
import { HssvConfigurationComponent } from "./theme/layout/hssv/hssv-configuration/hssv-configuration.component";
import { HssvNavBarComponent } from "./theme/layout/hssv/hssv-nav-bar/hssv-nav-bar.component";
import { HssvNavLeftComponent } from "./theme/layout/hssv/hssv-nav-bar/hssv-nav-left/hssv-nav-left.component";
import { HssvNavRightComponent } from "./theme/layout/hssv/hssv-nav-bar/hssv-nav-right/hssv-nav-right.component";
import { HssvNavigationComponent } from "./theme/layout/hssv/hssv-navigation/hssv-navigation.component";
import { HssvNavContentComponent } from "./theme/layout/hssv/hssv-navigation/hssv-nav-content/hssv-nav-content.component";
import { HssvNavLogoComponent } from "./theme/layout/hssv/hssv-navigation/hssv-nav-logo/hssv-nav-logo.component";
import { HssvNavCollapseComponent } from "./theme/layout/hssv/hssv-navigation/hssv-nav-content/hssv-nav-collapse/hssv-nav-collapse.component";
import { HssvNavGroupComponent } from "./theme/layout/hssv/hssv-navigation/hssv-nav-content/hssv-nav-group/hssv-nav-group.component";
import { HssvNavItemComponent } from "./theme/layout/hssv/hssv-navigation/hssv-nav-content/hssv-nav-item/hssv-nav-item.component";
import { NavigationHssvItem } from "./theme/layout/hssv/hssv-navigation/navigation-hssv";
import { HssvNavSearchComponent } from "./theme/layout/hssv/hssv-nav-bar/hssv-nav-left/hssv-nav-search/hssv-nav-search.component";

import { DeleteCameraSettingsClassModalComponent } from "./Modal/delete-camera-settings-class-modal/delete-camera-settings-class-modal.component";
import { ModalAdminCameraTimeComponent } from "./Modal/modal-admin-camera-time/modal-admin-camera-time.component";
import { ModalAdminCameraTimeUpdateComponent } from "./Modal/modal-admin-camera-time-update/modal-admin-camera-time-update.component";
import { ModalCameraSettingsClassAdminComponent } from "./Modal/camera-settings-class-admin/camera-settings-class-admin.component";
import { ModalAdminTaikhoanComponent } from "./Modal/modal-admin-taikhoan/modal-admin-taikhoan.component";

//import { ModalCameraSettingsClassAdminComponent } from './Modal/camera-settings-class-admin/camera-settings-class-admin.component';
//import { NgbModule } from '@ng-bootstrap/ng-bootstrap';
import { FormsModule } from "@angular/forms";
import { MatDialogModule } from "@angular/material/dialog";
import { MatFormFieldModule } from "@angular/material/form-field";
import { MatInputModule } from "@angular/material/input";
import { MatButtonModule } from "@angular/material/button";
import { MatButtonToggleModule } from "@angular/material/button-toggle";
import { MatDatepickerModule } from "@angular/material/datepicker";
import { MatNativeDateModule } from "@angular/material/core";
import { FontAwesomeModule } from "@fortawesome/angular-fontawesome";
import { ModalGVHSSVInsertComponent } from "./Modal/modal-gv-hssv-insert/modal-gv-hssv-insert.component";
import { ModalGvHssvUpdateComponent } from "./Modal/modal-gv-hssv-update/modal-gv-hssv-update.component";
import { ModalGvHssvDeleteComponent } from "./Modal/modal-gv-hssv-delete/modal-gv-hssv-delete.component";
import { ModalGvDiemdanhUpdateComponent } from "./Modal/modal-gv-diemdanh-update/modal-gv-diemdanh-update.component";
//npm i ngx-material-timepicker
//npm i ngx-filesaver@11.0.0
@NgModule({
  declarations: [
    AppComponent,
    AdminComponent,
    AuthComponent,
    ToggleFullScreenDirective,
    ConfigurationComponent,
    NavBarAdminComponent,
    NavLeftAdminComponent,
    NavRightAdminComponent,
    NavigationAdminComponent,
    NavContentAdminComponent,
    NavLogoAdminComponent,
    NavCollapseAdminComponent,
    NavGroupAdminComponent,
    NavItemAdminComponent,
    NavSearchAdminComponent,
    HssvComponent,
    HssvConfigurationComponent,
    HssvNavBarComponent,
    HssvNavLeftComponent,
    HssvNavItemComponent,
    HssvNavRightComponent,
    HssvNavigationComponent,
    HssvNavContentComponent,
    HssvNavLogoComponent,
    HssvNavCollapseComponent,
    HssvNavGroupComponent,
    HssvNavSearchComponent,
    DeleteCameraSettingsClassModalComponent,
    ModalAdminCameraTimeComponent,
    ModalAdminCameraTimeUpdateComponent,
    ModalCameraSettingsClassAdminComponent,
    ModalAdminTaikhoanComponent,
    GvConfigurationComponent,
    GvNavBarComponent,
    GvNavigationComponent,
    GvNavLeftComponent,
    GvNavRightComponent,
    GvNavContentComponent,
    GvNavLogoComponent,
    GvNavCollapseComponent,
    GvNavGroupComponent,
    GvNavItemComponent,
    GvNavSearchComponent,
    GvComponent,
    ModalGVHSSVInsertComponent,
    ModalGvHssvUpdateComponent,
    ModalGvHssvDeleteComponent,
    ModalGvDiemdanhUpdateComponent,
  ],
  imports: [
    BrowserAnimationsModule,
    BrowserModule,
    AppRoutingModule,
    SharedModule,
    NgbDropdownModule,
    NgbTooltipModule,
    HttpClientModule,
    NgbButtonsModule,
    NgbTabsetModule, //NgbModule,
    FormsModule,
    MatDialogModule,
    MatFormFieldModule,
    MatNativeDateModule,
    MatInputModule,
    MatDatepickerModule,
    MatButtonToggleModule,
    MatButtonModule,
    A11yModule,
    ClipboardModule,
    MatAutocompleteModule,
    DragDropModule,
    PortalModule,
    ScrollingModule,
    CdkStepperModule,
    CdkTableModule,
    CdkTreeModule,
    MatBadgeModule,
    MatBottomSheetModule,
    MatCardModule,
    MatCheckboxModule,
    MatChipsModule,
    MatStepperModule,
    MatDividerModule,
    MatExpansionModule,
    MatPaginatorModule,
    MatGridListModule,
    MatIconModule,
    MatListModule,
    MatMenuModule,
    MatProgressBarModule,
    MatProgressSpinnerModule,
    MatRadioModule,
    MatSelectModule,
    MatSidenavModule,
    MatSliderModule,
    MatSlideToggleModule,
    MatSnackBarModule,
    MatSortModule,
    MatTableModule,
    MatTabsModule,
    MatToolbarModule,
    MatTooltipModule,
    MatTreeModule,
    MDBBootstrapModule.forRoot(),
    FontAwesomeModule,
  ],
  providers: [NavigationAdminItem, NavigationHssvItem, NavigationGVItem],
  bootstrap: [AppComponent],
  //entryComponents: [ModalCameraSettingsClassAdminComponent]
  entryComponents: [
    MatDialogModule,
    ModalAdminCameraTimeComponent,
    ModalAdminCameraTimeUpdateComponent,
    DeleteCameraSettingsClassModalComponent,
    ModalCameraSettingsClassAdminComponent,
    ModalAdminTaikhoanComponent,
    ModalGVHSSVInsertComponent,
    ModalGvHssvUpdateComponent,
    ModalGvHssvDeleteComponent,
    ModalGvDiemdanhUpdateComponent,
  ],
})
export class AppModule {}
