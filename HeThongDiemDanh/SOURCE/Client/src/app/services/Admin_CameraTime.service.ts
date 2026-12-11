import { Injectable } from '@angular/core';
import { HttpClient, HttpParams, HttpHeaders } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class Admin_TimeClassService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GetDStimework(){
    return this.http.get<any>(this.server + '/admin-timework');
  }

  public Addtimework(idcamera, date, idtimefrom, idtimeto, malop) {
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idcamera: idcamera,
      date: date,
      idtimefrom: idtimefrom,
      idtimeto: idtimeto,
      malop: malop
    }
    return this.http.post<any>(this.server + '/admin-timework', params, { headers });
  }

  public Updatetimework(idtimework, idcamera, date, idtime, malop, idsubject) {
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idtimework: idtimework,
      idcamera: idcamera,
      date: date,
      idtime: idtime,
      malop: malop,
      idsubject: idsubject
    }
    return this.http.put<any>(this.server + '/admin-timework', params, { headers });
  }

  public Deletetimework(idtimework) {
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idtimework: idtimework
    }
    
    return this.http.post<any>(this.server + '/admin-timework-del', params, { headers });
  }

  public GetListidcamera(){
    return this.http.get<any>(this.server + '/admin-camera-getlistid'); 
  }

  public GetDSLop(){
    return this.http.get<any>(this.server + '/gv-dslop');
  }

  public GetListSubject(){
    return this.http.get<any>(this.server + '/admin-timework-subject');
  }

  public GetListTimeSubject(){
    return this.http.get<any>(this.server + '/admin-timework-timesubject');
  }
}
