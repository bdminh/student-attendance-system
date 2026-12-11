import { Injectable } from '@angular/core';
import { HttpClient, HttpParams, HttpHeaders } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class Admin_TaiKhoanService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GetDSHocSinh(malop) {
    const stringparams = 'malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };

    return this.http.get<any>(this.server + '/admin-hssv', options);
  }

  public GetDSLop(){
    return this.http.get<any>(this.server + '/gv-dslop');
  }

  public UpdateHocSinh(malop, maso){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      malop: malop,
      maso: maso
    }
    console.log(params);
    return this.http.put<any>(this.server + '/admin-hssv-hs', params, { headers });
  }

  public GenerateAccount(){
    return this.http.get<any>(this.server + '/admin-hssv-put');
  }

}
