import { Injectable } from "@angular/core";

export interface NavigationHssvItem {
  get(): any;
  id: string;
  title: string;
  type: "item" | "collapse" | "group";
  translate?: string;
  icon?: string;
  hidden?: boolean;
  url?: string;
  classes?: string;
  exactMatch?: boolean;
  external?: boolean;
  target?: boolean;
  breadcrumbs?: boolean;
  function?: any;
  badge?: {
    title?: string;
    type?: string;
  };
  children?: NavigationHssv[];
}

export interface NavigationHssv extends NavigationHssvItem {
  children?: NavigationHssvItem[];
}

const NavigationItems = [
  {
    id: "Setting",
    title: "Thông tin",
    type: "group",
    icon: "icon-navigation",
    children: [
      {
        id: "tables",
        title: "Thông tin cá nhân",
        type: "collapse",
        icon: "feather icon-user",
        children: [
          {
            id: "cameraclass",
            title: "Thông tin học sinh",
            type: "item",
            url: "/hssv/tables/infor",
            icon: "feather icon-user",
            classes: "nav-item",
          },
          {
            id: "cameratime",
            title: "Tải hình ảnh",
            type: "item",
            url: "/hssv/tables/uploadimage",
            icon: "feather icon-upload",
            classes: "nav-item",
          },
        ],
      },
    ],
  },
  {
    id: "pages",
    title: "Trang",
    type: "group",
    icon: "icon-pages",
    children: [
      {
        id: "auth",
        title: "Authentication",
        type: "collapse",
        icon: "feather icon-lock",
        children: [
          {
            id: "signout",
            title: "Sign out",
            type: "item",
            url: "/login",
            icon: "feather icon-log-out",
            target: true,
            breadcrumbs: false,
          },
        ],
      },
    ],
  },
];

@Injectable()
export class NavigationHssvItem {
  get() {
    return NavigationItems;
  }
}
