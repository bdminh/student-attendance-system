import { Injectable } from '@angular/core';
import { HttpClient, HttpParams, HttpHeaders } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class GV_DiemDanhService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GetDSDiemDanh(malop, date, idtime, gv_username) {
    const stringparams = 'malop=' + malop + '&date=' + date + '&idtime=' + idtime + '&username=' + gv_username;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + '/gv-dd', options);
  }

  public UpdateRecord(malop, maso, date, time, status, nhanxet) {
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      malop: malop,
      maso: maso,
      date: date,
      time: time,
      status: status,
      nhanxet: nhanxet,
    }

    return this.http.put<any>(this.server + '/gv-tk', params, { headers });
  }

  public GetDSLop(){
    return this.http.get<any>(this.server + '/gv-dslop');
  }

  public GetListTimeSubject(){
    return this.http.get<any>(this.server + '/admin-timework-timesubject');
  }
}
