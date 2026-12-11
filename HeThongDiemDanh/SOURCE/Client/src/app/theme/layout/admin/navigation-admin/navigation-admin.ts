import {Injectable} from '@angular/core';

export interface NavigationAdminItem {
  get(): any;
  id: string;
  title: string;
  type: 'item' | 'collapse' | 'group';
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
  children?: NavigationAdmin[];
}

export interface NavigationAdmin extends NavigationAdminItem {
  children?: NavigationAdminItem[];
}


const NavigationItems = [
  {
    id: 'taikhoan',
    title: 'Tài khoản',
    type: 'group',
    icon: 'icon-navigation',
    children: [
      {
        id: 'CreateAccount',
        title: 'Cấp tài khoản',
        type: 'item',
        url: '/admin/tables/taikhoan',
        icon: 'feather icon-user-plus',
        classes: 'nav-item-admin',
      }
    ]
  },
  {
    id: 'Setting',
    title: 'Cài đặt',
    type: 'group',
    icon: 'icon-item',
    children: [
      {
        id: 'tables',
        title: 'Cài đặt Camera',
        type: 'collapse',
        icon: 'feather icon-settings',
        children:  [
          {
            id: 'cameraclass',
            title: 'Theo lớp',
            type: 'item',
            url: '/admin/tables/cameraclass',
            icon: 'feather icon-map',
            classes: 'nav-item-admin',
          },
          {
            id: 'cameratime',
            title: 'Theo giờ điểm danh',
            type: 'item',
            url: '/admin/tables/cameratime',
            icon: 'feather icon-clock',
            classes: 'nav-item-admin',
          }
        ]
      }
    ]
  },
  {
    id: 'pages',
    title: 'Trang',
    type: 'group',
    icon: 'icon-pages',
    children: [
      {
        id: 'auth',
        title: 'Authentication',
        type: 'collapse',
        icon: 'feather icon-lock',
        children: [
          {
            id: 'signout',
            title: 'Sign out',
            type: 'item',
            icon: "feather icon-log-out",
            url: '/login',
            target: true,
            breadcrumbs: false
          }
        ]
      }
    ]
  }
];

@Injectable()
export class NavigationAdminItem {
  get() {
    return NavigationItems;
  }
}

