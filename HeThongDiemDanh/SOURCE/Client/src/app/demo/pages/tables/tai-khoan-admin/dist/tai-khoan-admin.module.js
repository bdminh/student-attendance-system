"use strict";
var __decorate = (this && this.__decorate) || function (decorators, target, key, desc) {
    var c = arguments.length, r = c < 3 ? target : desc === null ? desc = Object.getOwnPropertyDescriptor(target, key) : desc, d;
    if (typeof Reflect === "object" && typeof Reflect.decorate === "function") r = Reflect.decorate(decorators, target, key, desc);
    else for (var i = decorators.length - 1; i >= 0; i--) if (d = decorators[i]) r = (c < 3 ? d(r) : c > 3 ? d(target, key, r) : d(target, key)) || r;
    return c > 3 && r && Object.defineProperty(target, key, r), r;
};
exports.__esModule = true;
exports.TaiKhoanAdminModule = void 0;
var core_1 = require("@angular/core");
var common_1 = require("@angular/common");
var ng_bootstrap_1 = require("@ng-bootstrap/ng-bootstrap");
var paginator_1 = require("@angular/material/paginator");
var sort_1 = require("@angular/material/sort");
var input_1 = require("@angular/material/input");
var form_field_1 = require("@angular/material/form-field");
var mat_table_exporter_1 = require("mat-table-exporter");
var button_1 = require("@angular/material/button");
var table_1 = require("@angular/material/table");
var forms_1 = require("@angular/forms");
var dialog_1 = require("@angular/material/dialog");
var tai_khoan_admin_routing_module_1 = require("./tai-khoan-admin-routing.module");
var tai_khoan_admin_component_1 = require("./tai-khoan-admin.component");
var shared_module_1 = require("../../../../theme/shared/shared.module");
var TaiKhoanAdminModule = /** @class */ (function () {
    function TaiKhoanAdminModule() {
    }
    TaiKhoanAdminModule = __decorate([
        core_1.NgModule({
            imports: [
                common_1.CommonModule,
                tai_khoan_admin_routing_module_1.TaiKhoanAdminRoutingModule,
                shared_module_1.SharedModule,
                table_1.MatTableModule,
                paginator_1.MatPaginatorModule,
                sort_1.MatSortModule,
                form_field_1.MatFormFieldModule,
                input_1.MatInputModule,
                mat_table_exporter_1.MatTableExporterModule,
                button_1.MatButtonModule,
                ng_bootstrap_1.NgbModule,
                forms_1.FormsModule,
                dialog_1.MatDialogModule
            ],
            declarations: [
                tai_khoan_admin_component_1.TaiKhoanAdminComponent,
            ],
            entryComponents: [
                dialog_1.MatDialogModule
            ]
        })
    ], TaiKhoanAdminModule);
    return TaiKhoanAdminModule;
}());
exports.TaiKhoanAdminModule = TaiKhoanAdminModule;
