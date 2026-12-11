import { Component, OnInit } from '@angular/core';
import { UserService } from '../../../../services/Login.service';
import { Router } from "@angular/router";
import { CheckAuthentication } from '../../../../services/Auth.service';

@Component({
  selector: 'app-auth-signin',
  templateUrl: './auth-signin.component.html',
  styleUrls: ['./auth-signin.component.scss']
})
export class AuthSigninComponent implements OnInit {

  Username: string;
  Password: string;

  constructor(
    private service: UserService,
    private checkAuthentication: CheckAuthentication,
    private router: Router
  ) { }

  ngOnInit() {
  }

  login() {
    this.service.login(this.Username, this.Password).subscribe(response => {
      //if (this.checkAuthentication.check(response)) { return; }

      var result = JSON.parse(response);
      //alert(result.status);
      console.log(result);

      if (result.status == 0)
      {
        localStorage.setItem("Username", JSON.stringify({Username: this.Username }));
        localStorage.setItem("Status", JSON.stringify({Status: 0 }));
        this.router.navigate(["/admin/tables/taikhoan"]);
      }
      else if (result.status == 1)
      {
        localStorage.setItem("Username", JSON.stringify({Username: this.Username }));
        localStorage.setItem("Status", JSON.stringify({Status: 1 }));
        this.router.navigate(["/hssv"]);
      }
      else if (result.status == 2)
      {
        localStorage.setItem("Username", JSON.stringify({Username: this.Username }));
        localStorage.setItem("Status", JSON.stringify({Status: 2 }));
        this.router.navigate(["/gv"]);
      }
      else if (result.status == 3)
      {
        localStorage.setItem("Username", JSON.stringify({Username: this.Username }));
        localStorage.setItem("Status", JSON.stringify({Status: 3 }));
        this.router.navigate(["/gv"]);
      }
      else
      {
        alert("Email or password wrong!!!");
      }
    })
  }

}
