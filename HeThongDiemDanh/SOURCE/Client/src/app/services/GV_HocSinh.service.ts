import { Injectable } from '@angular/core';
import { HttpClient, HttpParams, HttpHeaders } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class GV_HocSinhService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GetDSHocSinh(Lop){
    const stringparams = 'lop='+Lop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    
    return this.http.get<any>(this.server + '/gv-hssv', options);
  }

  public InsertHocSinh(malop, maso, lastname, name, dateofbirth, phone, email) {
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      malop: malop,
      maso: maso,
      lastname: lastname,
      name: name,
      dateofbirth: dateofbirth,
      phone: phone,
      email: email
    }

    return this.http.post<any>(this.server + '/gv-hssv', params, { headers })
  }

  public UpdateHocSinh(idhssv, malop, maso, lastname, name, dateofbirth, phone, email) {
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idhssv: idhssv,
      malop: malop,
      maso: maso,
      lastname: lastname,
      name: name,
      dateofbirth: dateofbirth,
      phone: phone,
      email: email
    }

    return this.http.put<any>(this.server + '/gv-hssv', params, { headers })
  }

  public DeleteHocSinh(idhssv){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idhssv: idhssv
    }

    return this.http.post<any>(this.server + '/gv-hssv-del', params, { headers });
  }

  public GetDSLop(){
    return this.http.get<any>(this.server + '/gv-dslop');
  }
}
