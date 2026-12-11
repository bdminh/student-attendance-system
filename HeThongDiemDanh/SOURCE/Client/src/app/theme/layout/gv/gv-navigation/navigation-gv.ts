import { Injectable } from "@angular/core";

export interface NavigationGVItem {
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
  children?: NavigationGV[];
}

export interface NavigationGV extends NavigationGVItem {
  children?: NavigationGVItem[];
}

const NavigationItems = [
  {
    id: "tables",
    title: "Thông tin",
    type: "group",
    icon: "icon-navigation",
    children: [
      {
        id: "ThongTinLopHoc",
        title: "Thông tin lớp học",
        type: "item",
        url: "/gv/tables/hocsinh",
        icon: "feather icon-user",
        classes: "nav-item",
      },
    ],
  },
  {
    id: "tables",
    title: "Điểm danh",
    type: "group",
    icon: "icon-navigation",
    children: [
      {
        id: "DiemDanh",
        title: "Điểm danh học sinh",
        type: "item",
        url: "/gv/tables/diemdanh",
        icon: "feather icon-camera",
        classes: "nav-item",
      },
    ],
  },
  {
    id: "tables",
    title: "Thống kê",
    type: "group",
    icon: "icon-navigation",
    children: [
      {
        id: "StatisticByDay",
        title: "Thống kê theo ngày",
        type: "item",
        url: "/gv/tables/statisticbyday",
        icon: "feather icon-clock",
        classes: "nav-item",
      },
      {
        id: "StatisticByWeek",
        title: "Thống kê theo tuần",
        type: "item",
        url: "/gv/tables/statisticbyweek",
        icon: "feather icon-clock",
        classes: "nav-item",
      },
      {
        id: "StatisticByMonth",
        title: "Thống kê theo tháng",
        type: "item",
        url: "/gv/tables/statisticbymonth",
        icon: "feather icon-clock",
        classes: "nav-item",
      }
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
            icon: "feather icon-log-out",
            url: "/login",
            target: true,
            breadcrumbs: false,
          },
        ],
      }
    ],
  },
];

@Injectable()
export class NavigationGVItem {
  get() {
    return NavigationItems;
  }
}
