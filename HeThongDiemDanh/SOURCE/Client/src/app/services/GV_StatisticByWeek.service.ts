import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class GV_StatisticByWeekService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GV_GetFileExcelByWeek(date, malop) {
    const stringparams = 'malop=' + malop + '&date=' + date;
    const params = new HttpParams({fromString: stringparams});
    const options = { params: params };
    return this.http.get(this.server + "/gv/excelbyweek", { ...options, responseType: 'blob'});
  }

  public GV_StatisticByWeek(date, malop) {
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-week", options);
  }

  public GV_StatisticByWeekBySubject(date, malop) {
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-week-subject", options);
  }

  public GV_StatisticByWeekByStudent(date, malop){
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-week-student", options);
  }

  public GetDSLop(){
    return this.http.get<any>(this.server + '/gv-dslop');
  }

  public GetListSubject(){
    return this.http.get<any>(this.server + '/admin-timework-subject');
  }
}