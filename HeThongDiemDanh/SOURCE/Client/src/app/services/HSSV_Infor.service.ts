import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class HSSV_InforService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GetThongTinHocSinh(username){
    const stringparams = 'username=' + username;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + '/hssv-thongtin', options);
  }

}
