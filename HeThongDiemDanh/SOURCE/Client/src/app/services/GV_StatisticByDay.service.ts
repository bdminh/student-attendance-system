import { Injectable } from '@angular/core';
import { HttpClient, HttpParams, HttpHeaders, HttpResponse } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class GV_StatisticByDayService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GV_GetFileExcelByDay(date, malop) {
    const stringparams = 'malop=' + malop + '&date=' + date;
    const params = new HttpParams({fromString: stringparams});
    const options = { params: params };
    return this.http.get(this.server + "/gv/excelbyday", { ...options, responseType: 'blob'});
  }

  public GV_StatisticByDay(date, malop) {
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams });
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-day", options );
  }

  public GV_StatisticByDayBySubject(date, malop) {
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-day-subject", options);
  }

  public GV_StatisticByDayByStudent(date, malop){
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-day-student", options);
  }

  public GetDSLop(){
    return this.http.get<any>(this.server + '/gv-dslop');
  }

  public GetListSubject(){
    return this.http.get<any>(this.server + '/admin-timework-subject');
  }
}
