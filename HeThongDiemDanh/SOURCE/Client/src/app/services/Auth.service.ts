import { Injectable } from "@angular/core";
import {
  Router,
  CanActivate,
  ActivatedRouteSnapshot,
  RouterStateSnapshot,
} from "@angular/router";

@Injectable({
  providedIn: "root",
})
export class AuthGuard implements CanActivate {
  constructor(private router: Router) {}

  canActivate(route: ActivatedRouteSnapshot, state: RouterStateSnapshot) {
    if (localStorage.getItem("Username")) {
      return true;
    }

    this.router.navigate(["/login"]);

    return false;
  }
}

// @Injectable({
//   providedIn: "root",
// })
// export class AuthGuardAdmin implements CanActivate {
//   a: number;

//   constructor(private router: Router) {}

//   canActivate(route: ActivatedRouteSnapshot, state: RouterStateSnapshot) {
//     if (localStorage.getItem("Username")) {
//       alert(localStorage.getItem("Username"))
//       var status = JSON.parse(localStorage.getItem("Status"));
//       this.a = Number.parseInt(status['Status'])

//       if (this.a == 0) {
//         this.router.navigate(["/admin"]);
//         return true;
//       }  
//     }

//     this.router.navigate(["/login"]);    
//     return false;
//   }
// }

// @Injectable({
//   providedIn: "root",
// })
// export class AuthGuardHSSV implements CanActivate {
//   a: number;

//   constructor(private router: Router) {}

//   canActivate(route: ActivatedRouteSnapshot, state: RouterStateSnapshot) {
//     if (localStorage.getItem("Username")) {
//       var status = JSON.parse(localStorage.getItem("Status"));
//       this.a = Number.parseInt(status['Status']);

//       if (this.a == 1) {
//         this.router.navigate(["/hssv"]);
//         return true;
//       }
//     }

//     this.router.navigate(["/login"]);
//     return false;
//   }
// }

// @Injectable({
//   providedIn: "root",
// })
// export class AuthGuardGV implements CanActivate {
//   a: number; 

//   constructor(private router: Router) {}

//   canActivate(route: ActivatedRouteSnapshot, state: RouterStateSnapshot) {
//     if (localStorage.getItem("Username")) {
//       var status = JSON.parse(localStorage.getItem("Status"));
//       this.a = Number.parseInt(status['Status']);

//       if (this.a == 2 || this.a == 3) {
//         this.router.navigate(["/gv"]);
//         return true;
//       }
//     }
//     this.router.navigate(["/login"]);
//     return false;
//   }
// }

@Injectable({
  providedIn: "root",
})
export class LoggedIn implements CanActivate {
  a: number;

  constructor(private router: Router) {}

  canActivate(route: ActivatedRouteSnapshot, state: RouterStateSnapshot) {
    if (localStorage.getItem("Username")) {
      var status = JSON.parse(localStorage.getItem("Status"));
      this.a = Number.parseInt(status['Status'])

      if (this.a == 0) {
        this.router.navigate(["/admin"]);
      }
      else if (this.a == 1) {
        this.router.navigate(["/hssv"]);
      }
      else if (this.a == 2 || this.a == 3){
        this.router.navigate(["/gv"]);
      }
      return false;
    }
    return true;
  }
}

@Injectable({
  providedIn: "root",
})
export class CheckAuthentication {
  constructor(private router: Router) {}

  check(response) {
    var data = JSON.parse(response.replace(/NaN/g, "null"));

    if (data.code == 601) {
      localStorage.removeItem("Username");
      this.router.navigate(["/login"]);
      return true;
    }

    return false;
  }
}
