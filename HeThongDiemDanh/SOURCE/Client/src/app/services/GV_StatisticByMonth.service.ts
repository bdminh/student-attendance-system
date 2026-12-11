import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class GV_StatisticByMonthService {

  server: string = "http://localhost:5000/api"

  constructor(private http: HttpClient) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GV_GetFileExcelByMonth(date, malop) {
    const stringparams = 'malop=' + malop + '&date=' + date;
    const params = new HttpParams({fromString: stringparams});
    const options = { params: params };
    return this.http.get(this.server + "/gv/excelbymonth", { ...options, responseType: 'blob'});
  }

  public GV_StatisticByMonth(date, malop) {
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-month", options);
  }

  public GV_StatisticByMonthBySubject(date, malop) {
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-month-subject", options);
  }

  public GV_StatisticByMonthByStudent(date, malop){
    const stringparams = 'date=' + date + '&malop=' + malop;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get<any>(this.server + "/gv/statistic-month-student", options);
  }

  public GetDSLop(){
    return this.http.get<any>(this.server + '/gv-dslop');
  }

  public GetListSubject(){
    return this.http.get<any>(this.server + '/admin-timework-subject');
  }
}