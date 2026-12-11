import { Component, OnInit } from '@angular/core';

@Component({
  selector: 'app-nav-search-admin',
  templateUrl: './nav-search-admin.component.html',
  styleUrls: ['./nav-search-admin.component.scss']
})
export class NavSearchAdminComponent implements OnInit {

  public searchInterval: any;
  public searchWidth: number;
  public searchWidthString: string;

  constructor() {
    this.searchWidth = 0;
  }

  ngOnInit() {
  }

  searchOn() {
    document.querySelector('#main-search').classList.add('open');
    this.searchInterval = setInterval(() => {
      if (this.searchWidth >= 170) {
        clearInterval(this.searchInterval);
        return false;
      }
      this.searchWidth = this.searchWidth + 30;
      this.searchWidthString = this.searchWidth + 'px';
    }, 35);
  }

  searchOff() {
    this.searchInterval = setInterval(() => {
      if (this.searchWidth <= 0) {
        document.querySelector('#main-search').classList.remove('open');
        clearInterval(this.searchInterval);
        return false;
      }
      this.searchWidth = this.searchWidth - 30;
      this.searchWidthString = this.searchWidth + 'px';
    }, 35);
  }

}
